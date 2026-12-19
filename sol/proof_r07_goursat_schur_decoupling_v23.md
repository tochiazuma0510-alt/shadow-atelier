# R07 Goursat--Schur decoupling criterion v23

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

V21 and v22 are instances of one homological separation principle.  For a
joint marked quotient, Goursat first produces a common quotient $U$.  If the
R07 value dies in $U$, the only remaining obstruction to separating it by a
commutator is a transgression from the Schur multiplier $H_2(U,\mathbf Z)$.

This gives a theorem, not merely a search filter.  In particular, a common
quotient of order prime to three cannot obstruct the order-nine R07 value,
and neither can a cyclic common quotient on which that value is trivial.

## 1. General commutator-separation lemma

Let $F=F(x,y)$ and let

$$
q_D:F\twoheadrightarrow D,
\qquad
q_T:F\twoheadrightarrow T
\tag{1.1}
$$

be finite marked quotients.  Put

$$
H=\operatorname{im}(q_D,q_T)\leq D\times T.
\tag{1.2}
$$

Goursat's lemma supplies a finite group $U$ and epimorphisms

$$
\alpha:D\twoheadrightarrow U,
\qquad
\beta:T\twoheadrightarrow U
\tag{1.3}
$$

such that

$$
H=D\times_U T
=\{(d,t):\alpha(d)=\beta(t)\}.
\tag{1.4}
$$

Let $g\in D'$ have finite order $r$ and suppose

$$
\alpha(g)=1.
\tag{1.5}
$$

Write $N=\ker\alpha$.

### Lemma 1.1 (Schur-transgression location)

The class of $g$ in

$$
\frac{N\cap D'}{[D,N]}
\tag{1.6}
$$

lies in the image of the transgression from $H_2(U,\mathbf Z)$.  In
particular, if

$$
\gcd\bigl(r,|H_2(U,\mathbf Z)|\bigr)=1,
\tag{1.7}
$$

then

$$
g\in[D,N].
\tag{1.8}
$$

#### Proof

The homology five-term exact sequence for
$1\to N\to D\to U\to1$ contains

$$
H_2(D,\mathbf Z)\longrightarrow H_2(U,\mathbf Z)
\stackrel{\mathrm{tr}}{\longrightarrow}N/[D,N]
\longrightarrow D^{\mathrm{ab}}
\longrightarrow U^{\mathrm{ab}}\longrightarrow0.
\tag{1.9}
$$

The kernel of $N/[D,N]\to D^{\mathrm{ab}}$ is exactly
$(N\cap D')/[D,N]$.  Exactness gives the first assertion.  The order of
the class of $g$ divides $r$, while its order also divides the order of the
finite image of $H_2(U,\mathbf Z)$.  Under (1.7) it is therefore trivial,
which is (1.8). $\square$

### Theorem 1.2 (Goursat--Schur commutator decoupling)

Under (1.5) and (1.7), there is a word $f\in[F,F]$ such that

$$
q_D(f)=g,
\qquad
q_T(f)=1.
\tag{1.10}
$$

The same conclusion holds without (1.7) whenever $H_2(U,\mathbf Z)=0$.

#### Proof

By Lemma 1.1, write $g$ as a product of commutators

$$
g=\prod_i[d_i,n_i],
\qquad d_i\in D,\quad n_i\in N.
\tag{1.11}
$$

For every $d_i$, choose $t_i\in T$ with
$\beta(t_i)=\alpha(d_i)$.  Then both $(d_i,t_i)$ and $(n_i,1)$ belong to
the fibre product $H$, and

$$
\prod_i[(d_i,t_i),(n_i,1)]=(g,1).
\tag{1.12}
$$

Thus $(g,1)\in H'$.  Since $F\twoheadrightarrow H$, the image of
$[F,F]$ is $H'$, proving (1.10). $\square$

Two immediate versions are useful:

1. If $U$ is cyclic, then $H_2(U,\mathbf Z)=0$.
2. If $3\nmid|U|$ and $r$ is a power of three, then (1.7) holds.  Indeed,
   positive-degree integral homology of a finite group is annihilated by
   its order, by restriction--transfer, so $H_2(U,\mathbf Z)$ has no
   three-primary part.

## 2. Application to R07

Take

$$
D=G_{36}\times C_3,
\qquad
g=\bar g=(g_{07},1).
\tag{2.1}
$$

The pinned data give

$$
\bar g\in G_{36}'\times1,
\qquad
\operatorname{ord}(\bar g)=9.
\tag{2.2}
$$

Let $T$ be any finite marked quotient.  If its Goursat common quotient with
$D$ satisfies

$$
\alpha(\bar g)=1
\quad\text{and}\quad
3\nmid |H_2(U,\mathbf Z)|,
\tag{2.3}
$$

Theorem 1.2 gives a commutator word $f_T$ with values $(\bar g,1)$.  Hence
$(0,f_T)$ is the R07 shadow in the $D$ coordinate and the identity shadow
in the $T$ coordinate.  As in v22, it is settled on the marked joint image,
and v19 supplies its four-forget $B_4$ component.

### Corollary 2.1

The identity-decoupled R07 lift exists in each of the following cases.

1. $T$ is perfect.  Then the common quotient $U$ is both solvable and
   perfect, hence trivial; this recovers v21.
2. $T$ is an extension of $PSL(2,8)$ by a three-group.  V22 proves that
   $U$ is trivial or $C_3$ and that $\alpha(\bar g)=1$; this recovers the
   pure three-kernel theorem.
3. $T$ is an extension of $PSL(2,8)$ by a group of order prime to three.
   The solvable common quotient $U$ has order prime to three, so both parts
   of (2.3) are automatic.  This gives an existence proof complementary to
   the explicit scalar formula of v20.
4. More generally, the same conclusion holds whenever $U$ is cyclic and
   $\alpha(\bar g)=1$.

For any cofiltered inverse system all of whose stages satisfy (2.3), the
closed commutator fibres

$$
\{f\in[\widehat F,\widehat F]:q_D(f)=\bar g,\ q_T(f)=1\}
\tag{2.4}
$$

have the finite-intersection property.  Compactness therefore gives one
compatible profinite word through the entire system.

## 3. What a surviving single-factor obstruction must contain

Theorem 1.2 gives a sharp necessary location for failure of the
identity-decoupled construction.  If no commutator word with values
$(\bar g,1)$ exists, then at least one of the following occurs:

$$
\boxed{
\alpha(\bar g)\ne1
\quad\text{or}\quad
[\bar g]\ne0\text{ in }
(\ker\alpha\cap D')/[D,\ker\alpha].}
\tag{3.1}
$$

In the second case the five-term sequence places the nonzero class in a
three-primary image of $H_2(U,\mathbf Z)$.  Thus the possible obstruction
is not an unspecified nonlinearity: it is supported either by a common
solvable quotient which actually sees the R07 order-nine value, or by a
three-primary Schur transgression in that common quotient.

Condition (3.1) concerns the convenient identity component in the added
factor.  Its failure does not prove that every nonidentity $B_3$ component
over the same quotient is impossible.  Likewise, even success at every
single-factor stage does not make the four-forget products cofinal among
all $PB_4$ refinements.  The genuinely coupled $PB_4$ correction problem
remains outside this theorem.
