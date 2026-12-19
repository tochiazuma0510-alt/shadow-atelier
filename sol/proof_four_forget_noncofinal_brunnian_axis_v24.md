# Four-forget noncofinality and the unavoidable Brunnian axis v24

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

The four-forget theorem v19 explains why the first $B_4$ component is easy.
This note proves the complementary statement: four-forget components can
never by themselves be cofinal among the original $B_4$ windows.  They all
annihilate one explicit nontrivial Brunnian braid.

Thus an all-stage explicit $B_3$ lift, even through every marked extension
of its finite factor, still leaves one genuinely $B_4$ direction.  That
direction is exactly the finite images of the Brunnian subgroup in which
BRUN-DEF places the pentagon residual.

## 1. An explicit nontrivial Brunnian braid

Let $d_i:PB_4\to PB_3$ delete strand $i$, and put

$$
\operatorname{Brun}_4=\bigcap_{i=1}^4\ker d_i.
\tag{1.1}
$$

Consider the literal pure braid

$$
\boxed{
b_4=[[x_{14},x_{24}],x_{34}].}
\tag{1.2}
$$

### Lemma 1.1

The element $b_4$ belongs to $\operatorname{Brun}_4$ and is nontrivial.

#### Proof

If strand $4$ is deleted, all three generators in (1.2) vanish.  If strand
$1$ is deleted, $x_{14}$ vanishes; if strand $2$ is deleted, $x_{24}$
vanishes; and if strand $3$ is deleted, $x_{34}$ vanishes.  In every case
one entry of the inner or outer commutator is the identity, so

$$
d_i(b_4)=1\qquad(1\leq i\leq4).
\tag{1.3}
$$

For nontriviality, use the Fadell--Neuwirth exact sequence obtained by
deleting strand $4$:

$$
1\longrightarrow
\langle x_{14},x_{24},x_{34}\rangle
\longrightarrow PB_4\stackrel{d_4}{\longrightarrow}PB_3
\longrightarrow1,
\tag{1.4}
$$

whose kernel is the free group of rank three on the displayed generators.
The word $[[x_{14},x_{24}],x_{34}]$ is a nontrivial basic commutator in
that free group.  Hence it is nontrivial in $PB_4$. $\square$

## 2. Every four-forget quotient kills $b_4$

For a marked $B_3$ quotient $PB_3\twoheadrightarrow Q$, let

$$
\Psi_Q:PB_4\longrightarrow Q^4
\tag{2.1}
$$

be the product of the four deletion maps, as in v19, and set

$$
C_Q=\ker\Psi_Q.
\tag{2.2}
$$

Equation (1.1) immediately gives

$$
\operatorname{Brun}_4\leq C_Q,
\qquad
b_4\in C_Q
\tag{2.3}
$$

for every $Q$.  This remains true after taking any intersection of such
four-forget kernels.

### Theorem 2.1 (FF-NONCOFINAL)

The family of four-forget kernels $\{C_Q\}$ is not cofinal in
$\operatorname{NFI}_{PB_4}(B_4)$, nor in its isolated subposet.

#### Proof

Braid groups are residually finite.  Since $b_4\ne1$, there is a finite
quotient of $B_4$ in which $b_4$ is nontrivial.  If $L$ is the intersection
of its kernel with $PB_4$, then

$$
L\triangleleft B_4,
\qquad
[PB_4:L]<\infty,
\qquad
b_4\notin L.
\tag{2.4}
$$

No $C_Q$ can be contained in $L$, because every $C_Q$ contains $b_4$ by
(2.3).  For the isolated poset, use the standard cofinality theorem to
choose an isolated $J\leq L$.  Again $b_4\notin J$, so no $C_Q$ is
contained in $J$.  This proves both failures of cofinality. $\square$

The same proof applies to any proposed family all of whose kernels contain
$\operatorname{Brun}_4$.

## 3. Exact relation with the pentagon residual

For $f\in[F_2,F_2]$, write the ordered pentagon defect as

$$
D(f)=
\varphi_{12,3,4}(f)^{-1}
\varphi_{1,2,34}(f)^{-1}
\varphi_{234}(f)
\varphi_{1,23,4}(f)
\varphi_{123}(f).
\tag{3.1}
$$

BRUN-DEF gives the exact universal inclusion

$$
D(f)\in\operatorname{Brun}_4.
\tag{3.2}
$$

On every four-forget quotient, (3.2) is killed automatically; v19 computes
the stronger literal identity that both sides of the pentagon equal the
same tuple.  On a general finite $B_4$ refinement, however, the image of
$\operatorname{Brun}_4$ need not vanish.  The noncofinality theorem proves
that such refinements are unavoidable in the original inverse limit.

Thus the division of labour is now exact:

$$
\boxed{
\begin{array}{c|c}
\text{deletion-visible quotient}&
\text{four-forget construction v19--v23}\cr
\text{deletion-invisible kernel}&
\text{Brunnian correction problem.}
\end{array}}
\tag{3.3}
$$

## 4. The remaining correction theorem

Suppose a coarse word $f$ already satisfies both $B_3$ hexagons and all
side gates.  An allowed refinement replaces it by $fw$, where $w$ lies in
the typed $B_3$ correction fibre.  The exact pentagon update is nonlinear:

$$
D(fw)=Q_f(w)^{-1}D(f)P_f(w),
\tag{4.1}
$$

with the five transported coface values constrained to come from the one
word $w$; this is v3, equations (6.5)--(6.7).  Therefore BRUN-DEF alone
does not solve the correction.  What remains to be proved is the following
residual-specific statement along a cofinal nested ladder:

$$
\boxed{
\text{every actual }D(f_n)\text{ in the finite Brunnian image is absorbed
by one admissible }w_{n+1},
}
\tag{4.2}
$$

simultaneously with the two hexagons and the automorphism gates.  It is not
necessary to prove surjectivity onto every Brunnian element, only absorption
of the actual compatible residuals.  Conversely, one finite typed level at
which all admissible corrections miss the inverse of the actual residual
is a valid fake certificate.

## 5. Consequence for the explicit-lift programme

The result confirms both parts of the working intuition:

1. Once an explicit settled $B_3$ word is known, its first $B_4$ component
   is essentially automatic (v19), and broad factor-extension towers are
   handled by v20--v23.
2. A complete original $B_4$ lift is strictly stronger, because the
   Brunnian subgroup is invisible to every deletion quotient and is
   detected by isolated finite windows.

Accordingly, further work on single-factor $B_3$ extensions alone cannot
finish the Ihara witness.  The next mathematical target is a typed
Brunnian absorption theorem for the actual R07 residuals.  V15--v16 prove
its first degree-five linear gate, but not its cofinal nonlinear form.
