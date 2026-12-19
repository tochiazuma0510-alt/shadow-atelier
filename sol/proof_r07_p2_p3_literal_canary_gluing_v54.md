# R07 p=2/p=3 literal-canary gluing v54

Author: Sol / 2026-08-25

Status: **superseded as a proof by v55**; `verified=false`,
`cross_checked=false` for the combined word.  Lemma 2.1 correctly describes
the source image, but an arbitrary preimage of its source tuple need not
retain the five $Q_{4,p}$ coface values.  Therefore Sections 2--3 below are
not sufficient for the literal conclusion.  V55 repairs the gap by applying
coprime gluing to the kernel of the coarse map after adjoining the source
$Q_p$ value and all five coface evaluations; v56 gives the explicit power
formula.  Do not cite v54 alone for a combined literal canary.

The fixed-row36 prime-local receipts contain more than two unrelated positive
tests.  Their R07 survivors have the same coarse
$G_{36}\times PSL(2,8)$ value and can be glued, by Goursat, to one common-word
solution of the joint $p=2,3$ literal canary.

Concretely, let

$$
A=G_{36}\times S,
\qquad S=PSL(2,8),
\tag{0.1}
$$

and let $Q_2,Q_3$ be the frozen corrected prime-local quotient factors in the
159o row36 receipts.  Write

$$
\Gamma _2=\operatorname{im}(F_2\longrightarrow A\times Q_2),
\qquad
\Gamma _3=\operatorname{im}(F_2\longrightarrow A\times Q_3).
\tag{0.2}
$$

The frozen computations give

$$
\Gamma _3=A\times Q_3,
\qquad
|Q_3|=2187,
\qquad
|\Gamma _2^{\rm ab}|=16.
\tag{0.3}
$$

Then there is one commutator word $f_{23}\in[F_2,F_2]$ whose marked value in
the joint image

$$
\Gamma _{23}:=
\operatorname{im}(F_2\longrightarrow A\times Q_2\times Q_3)
\tag{0.4}
$$

has R07 coarse coordinate, and for which the two literal hexagons, printed
ordered A.18 pentagon, and onto gate all hold simultaneously.  Thus the R07
branch survives the combined corrected $p=2$ and $p=3$ finite literal
canary.

This is a genuine one-word gluing statement, not an assertion that two
unrelated words are compatible.  It is not yet a named cofinal rung or a
typed B4-shadow witness.

## 1. Frozen positive rows

The final p=2 independent verdict is

`crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_derivation_v4_20260824.json`,

with SHA-256
`5d79230c88dded6532fecb1b37e544b1e1c5b654303630ed5398c063a416db69`.
It closes the complete 64-row claim cover.  Its survivor `P2R00004` has

$$
\begin{aligned}
m&=0,\\
L&=(0,0,0,0,0,0),\\
g_{36}&=[[4,0],[32,0],[0,0]],\\
g_S&=1,\\
q_2&=1.
\end{aligned}
\tag{1.1}
$$

It passes charming, both literal hexagons, onto, and literal Dpap identity.

The final p=3 independent verdict is

`crosscheck/verdicts/d972_row36_bridge_crosscheck_p3_outcome_v3_20260824.json`,

with SHA-256
`1edd6e6c35dc75d390ec8b9395efe837c07cf80c2aecfc98ab460da881e35797`.
It closes the complete 34,992-row claim cover.  Its survivor `P3R00023` has

$$
\begin{aligned}
m&=0,\\
L&=(0,0,0,0,0,0),\\
g_{36}&=[[4,0],[32,0],[0,0]],\\
g_S&=1,\\
q_3&=1.
\end{aligned}
\tag{1.2}
$$

It passes the same gates.  By v8, the common coarse word value

$$
g_{07}:=([[4,0],[32,0],[0,0]],1_S)
\tag{1.3}
$$

is exactly the R07 mark, not merely an unspecified point above roof row36.

The equality of the $A$ coordinates in (1.1)--(1.2) is load-bearing.  Equal
roof reduction alone would not suffice.

## 2. The joint image is a direct product over the new 3-factor

### Lemma 2.1 (COPRIME-GOURSAT)

The natural marked image is

$$
\boxed{\Gamma _{23}=\Gamma _2\times Q_3.}
\tag{2.1}
$$

Here the $A$ coordinate is already contained in $\Gamma _2$; projection of
the right side to $A\times Q_3$ is the map defining $\Gamma _3$.

#### Proof

The map $F_2\to\Gamma _2$ is onto by definition, and the map $F_2\to Q_3$
is onto by the frozen marked construction.  Hence the image in
$\Gamma _2\times Q_3$ is subdirect.  By Goursat, a proper subdirect product
would yield a common nontrivial quotient of $\Gamma _2$ and $Q_3$.

Every quotient of the finite $3$-group $Q_3$ is a $3$-group.  A nontrivial
$3$-group has a nontrivial quotient $C_3$.  But (0.3) gives

$$
|\Gamma _2^{\rm ab}|=16,
\tag{2.2}
$$

so $\Gamma _2$ has no quotient $C_3$.  Thus no nontrivial common quotient
exists, and the subdirect product is the full direct product. $\square$

Notice that the $PSL(2,8)$ factor causes no illicit primewise splitting: it
is retained inside the common coarse factor $A\leq\Gamma _2$.  Only the new
$Q_3$ coordinate is separated by Lemma 2.1.

## 3. One common word and all gates

Let

$$
u_2=(g_{07},1_{Q_2})\in\Gamma _2,
\qquad
u_3=(g_{07},1_{Q_3})\in\Gamma _3
\tag{3.1}
$$

be the two cross-checked survivor values.  By Lemma 2.1 the tuple

$$
u_{23}=(u_2,1_{Q_3})
\in\Gamma _2\times Q_3=\Gamma _{23}
\tag{3.2}
$$

is the value of one word of $F_2$.  Its projection to
$A\times Q_3$ is exactly $u_3$, because the $A$ coordinate of $u_2$ is
$g_{07}$.

Both frozen survivor values satisfy charming.  Equivalently,
$u_2\in\Gamma _2'$ and $1_{Q_3}\in Q_3'$.  Therefore

$$
u_{23}\in(\Gamma _2\times Q_3)'
=\Gamma _2'\times Q_3'.
\tag{3.3}
$$

Since the image of $[F_2,F_2]$ is the derived subgroup of every marked
quotient, choose the preimage in (3.2) to be a commutator word $f_{23}$.

Every hexagon and pentagon evaluation is functorial under quotient maps and
equality in a direct product is coordinatewise.  The $\Gamma _2$ coordinate
is `P2R00004`, while the $A\times Q_3$ coordinate is `P3R00023`; hence both
literal hexagons and the printed A.18 product vanish in $\Gamma _{23}$.

For onto, the induced image projects onto $\Gamma _2$ by the p=2 survivor
test and onto $Q_3$ by the p=3 survivor test.  Any proper subdirect image
would again give a nontrivial common quotient of $\Gamma _2$ and $Q_3$,
which Lemma 2.1 excludes.  Thus the induced map is onto $\Gamma _{23}$.
The unit gate is automatic because $m=0$.  This proves the theorem.

## 4. What this closes and what it does not

This note closes the logical gap

$$
\text{separate p=2 and p=3 words}
\quad\not\Rightarrow\quad
\text{one common word}
\tag{4.1}
$$

for the two corrected row36 literal canaries: here one common word exists by
the exact Goursat argument.

The two canaries were deliberately not promoted by their execution contracts
to a named `K2`, an all-prime statement, or a cofinal B4 ladder.  This proof
does not bypass that typing boundary.  In particular it does not show that
the full $PSL(2,8)$-formation correction fibre is nonempty at every finite
B4 window.  It therefore proves neither an Ihara witness nor a fake
certificate.

The immediate finite successor is now sharply defined: form the explicit
joint marked quotient $\Gamma _{23}$, materialize one signed source word for
(3.2), and independently replay the two hexagons, literal A.18, charming,
and onto in that single quotient.  That computation can promote the combined
tuple from a paper-glued consequence to a cross-checked finite certificate.
