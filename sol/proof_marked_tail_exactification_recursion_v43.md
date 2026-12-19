# Marked tail exactification recursion v43

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false.  The abstract theorem is
independent of computation.  The R07 stabilization antecedent now has the
closed-form paper proof v44; task-162 supplies a separate finite replay.

Let

$$
q:F\twoheadrightarrow Q,
\qquad N=\ker q,
\tag{0.1}
$$

where $F$ is a free group and $Q$ is finite.  Suppose that

$$
\gamma_cQ=\gamma_{c+1}Q.
\tag{0.2}
$$

Then every homogeneous correction in every degree $r\geq c$ has a
representative in the exact marked kernel.  More constructively, an
arbitrary raw degree-$r$ correction can be repaired by multiplying it by a
tail beginning in degree $r+1$:

$$
\boxed{
\forall a\in\gamma_rF\ \exists b\in\gamma_{r+1}F:
q(ab^{-1})=1,
\quad
ab^{-1}\equiv a\pmod{\gamma_{r+1}F}.}
\tag{0.3}
$$

This is the constructive content behind v40.  It means that preserving the
fixed finite R07 mark never removes a lower-central correction direction
after stabilization: one first chooses the correction demanded by the GT
relations, then exactifies its finite mark with a one-degree-deeper tail.

## 1. One-step tail surgery

### Theorem 1.1 (TAIL-EXACT)

Assume

$$
\gamma_rQ=\gamma_{r+1}Q.
\tag{1.1}
$$

For every $a\in\gamma_rF$, there is $b\in\gamma_{r+1}F$ satisfying
(0.3).

#### Proof

The value $q(a)$ belongs to $\gamma_rQ$.  By (1.1) it belongs to
$\gamma_{r+1}Q$.  Surjectivity of $q$ gives

$$
q(\gamma_{r+1}F)=\gamma_{r+1}Q,
\tag{1.2}
$$

so choose $b\in\gamma_{r+1}F$ with $q(b)=q(a)$.  Then
$k=ab^{-1}$ lies in $N\cap\gamma_rF$, while $b$ is trivial in
$\gamma_rF/\gamma_{r+1}F$.  Hence $k$ and $a$ have the same degree-$r$
class. $\square$

### Corollary 1.2 (set-theoretic exactifier)

Choose any set-theoretic lift

$$
s_r:\gamma_rQ=\gamma_{r+1}Q\longrightarrow\gamma_{r+1}F
\quad\text{with}\quad q\circ s_r=\operatorname{id}.
\tag{1.3}
$$

Then

$$
\mathcal E_r(a):=a\,s_r(q(a))^{-1}
\tag{1.4}
$$

maps $\gamma_rF$ into $N\cap\gamma_rF$ and induces the identity on
$\gamma_rF/\gamma_{r+1}F$.  No homomorphism property of $s_r$ or
$\mathcal E_r$ is claimed or needed.

For a finite marked permutation quotient, (1.3) is algorithmic: enumerate
words in the fixed finite generating set of $\gamma_{r+1}Q$, retain one
word for each element, and substitute the marked generators of $F$.

## 2. Recursive use without corrupting an earlier jet

Suppose a prefix $f_{<r}$ already satisfies the desired relations modulo
degree $r$ and has exact mark $q(f_{<r})=a_0$.  Let

$$
C_r\in\Lambda_r=\gamma_rF/\gamma_{r+1}F
\tag{2.1}
$$

be any solution of the actual degree-$r$ affine relation equation.  Choose
a raw Hall word $a_r\in\gamma_rF$ representing $C_r$, and put

$$
k_r=\mathcal E_r(a_r)\in N\cap\gamma_rF.
\tag{2.2}
$$

Then

$$
f_{<r+1}:=f_{<r}k_r
\tag{2.3}
$$

has the same exact finite mark, applies precisely the requested
degree-$r$ correction, and changes no lower degree.  The tail in
$\gamma_{r+1}F$ contributes only to the next affine residual; it is not
dropped.  At degree $r+1$ it is included in the literal residual and is
corrected by the next application of the same construction.

Consequently, if the actual integral relation equation has a solution in
every degree $r\geq c$, then (2.2)--(2.3) constructs a compatible exact-mark
solution in the lower-central completion.  This implication includes all
filtered affine terms because every newly introduced tail is carried into
the next literal residual.

The converse is immediate: an exact-mark all-degree branch supplies a
solution class at each homogeneous stage.  Thus, after (0.2), the marked
condition contributes no additional homogeneous obstruction; all remaining
lower-central obstructions are relation-matrix obstructions.

## 3. R07 specialization

For

$$
Q=(G_{36}\times PSL(2,8))\times C_3,
\tag{3.1}
$$

V40 reduces stabilization to the lower-central series of $G_{36}$, and
v44 proves directly that

$$
|\gamma_rG_{36}|=
23328,1458,729,729,729,729,729
\qquad(1\leq r\leq7),
\tag{3.2}
$$

with the final value continuing for every $r\geq3$.  Thus the stabilization
point is already

$$
\gamma_3Q=\gamma_4Q.
\tag{3.3}
$$

Theorem 1.1 therefore applies integrally to every R07 correction degree
$r\geq3$, including the possible $2$-primary part left open by v32.  The
independent producer/checker runs are evidence for the pinned finite model,
not a premise of this paper deduction.

In degree five the practical form is especially simple.  A raw Hall word
for the relation correction has some value in $\gamma_5Q$; because
$\gamma_5Q=\gamma_6Q$, a word from $\gamma_6F$ with the same finite value
exists, and its inverse is the required exact-mark tail.  The task-162
producer is constructing this literal instance; its coefficients and word
are not promoted here until independent replay completes.

## 4. Boundary

The recursion constructs an exact-mark lift in the lower-central
completion once the integral relation equations are soluble.  The
lower-central topology is not cofinal in the full finite-index topology of
$PB_4$ or its Brunnian subgroup.  Therefore TAIL-EXACT does not absorb an
arbitrary $PSL(2,8)$-bearing finite B4 chief layer and does not prove
membership in $\mathcal K_S^{GT}$.

No original profinite cofinal lift, fake certificate, or Ihara witness is
asserted here.
