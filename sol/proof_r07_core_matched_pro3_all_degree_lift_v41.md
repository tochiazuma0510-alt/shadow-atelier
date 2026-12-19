# R07 core-matched pro-3 all-degree lift v41

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.  The
arithmetic unit input is the paper-proof BH-BRIDGE chain audited in
`sol/sol_reply_109_math35.md` and repaired in
`docs/notes/bhunt_l1_bridge_v1_1_erratum.md`; it is not a Lean certificate.

Let

$$
q:\widehat F_2\twoheadrightarrow
Q=(G_{36}\times PSL(2,8))\times C_3
\tag{0.1}
$$

be the exact R07 marked quotient, and let

$$
f_0=f_{07}^{(4)}\in[F_2,F_2]
\tag{0.2}
$$

be the explicit class-four word of v12.  Thus

$$
q(f_0)=R07,\qquad
\log f_0=h_3+O(5),\qquad
h_3=[X+Y,[X,Y]].
\tag{0.3}
$$

Here $GT_1^{(3)}$ denotes the original Drinfeld equations interpreted in
the free pro-$3$ group and the corresponding pro-$3$ pure braid groups;
it is not the graded group $GRT_1$.

There exists a single profinite commutator word $f_{(3)}$ with the same
exact marked value such that its image in the free pro-$3$ group is an
all-degree original $GT_1$ word and agrees with $f_0$ through degree four:

$$
\boxed{
q(f_{(3)})=R07,\qquad
\pi_3(f_{(3)})\in GT_1^{(3)},\qquad
\log\pi_3(f_{(3)})=h_3+O(5).}
\tag{0.4}
$$

Consequently the core-matched explicit recursion has no $3$-primary
obstruction at any lower-central degree.  This is stronger than checking
the homogeneous matrices $\mathcal D_5,\mathcal D_6,\ldots$ one at a time,
but it does not solve any nonnilpotent $PSL(2,8)$-bearing B4 window.

## 1. A 3-adic arithmetic GT element with unit cubic jet

The repaired BH-BRIDGE theorem gives

$$
\sigma\in G_{\mathbf Q(\mu_{3^\infty})}
\tag{1.1}
$$

for which the Soul\'e character $\kappa_3^{(3)}(\sigma)$ is a
$3$-adic unit.  Project the Ihara action to the free pro-$3$ group.  Since
$\sigma$ fixes all $3$-power roots of unity, its $3$-adic cyclotomic
coordinate is one, so

$$
g_\sigma=(\lambda_\sigma,F_\sigma)=(1,F_\sigma)
\in GT_1^{(3)}.
\tag{1.2}
$$

The convention comparison audited in Sol 109 gives

$$
\log F_\sigma
=
a h_3+O(4),
\qquad
a=-\frac{\kappa_3^*(\sigma)}2\in\mathbf Z_3^\times.
\tag{1.3}
$$

Here $O(4)$ initially means that only the degree-three class has been
specified.  The factor $2$ and the normalization factor in $\kappa_3^*$
are $3$-adic units.

The IA-automorphism group of a finitely generated free pro-$3$ group is a
pro-$3$ group.  One quick proof is to pass to the finite characteristic
$3$-group quotients: on each quotient, the automorphisms acting trivially
on the Frattini quotient form a $3$-group by the Burnside basis theorem;
their inverse limit is the IA group.  The $GT_1^{(3)}$ action embeds in this
IA group: if the induced automorphism is the identity, then $F$ centralizes
$y$; the centralizer of a free pro-$3$ generator is $\overline{\langle
y\rangle}$, whose intersection with the closed commutator subgroup is
trivial, so $F=1$.  Hence the procyclic closure of $g_\sigma$ is pro-$3$
and admits $\mathbf Z_3$-powers.  Put

$$
G_H:=(1,F_H):=g_\sigma^{\,a^{-1}}\in GT_1^{(3)}.
\tag{1.4}
$$

The first nonzero lower-central class is additive under the GT group law,
so

$$
\log F_H=h_3+O(4).
\tag{1.5}
$$

## 2. Degree-four rigidity

V26 constructs a rational original $GT_1$ point $F^{\rm rat}$ with

$$
\log F^{\rm rat}=h_3+O(5).
\tag{2.1}
$$

View it over $\mathbf Q_3$, and map $G_H$ to the prounipotent
$\mathbf Q_3$ completion.  The quotient of these two $GT_1$ elements has
no term below degree four.  If its degree-four term were nonzero, that
first term would lie in the degree-four tangent Lie algebra.  The
low-weight stable-derivation table (with primary-source pins reproduced in
`docs/scout/l4_grt_dimension_tables_v1.md`) gives

$$
\mathfrak{grt}_{1,4}(\mathbf Q_3)=0.
\tag{2.2}
$$

The $GRT_1$--$GT_1$ associator torsor identifies the corresponding tangent
spaces.  Therefore the quotient actually begins in degree five, and

$$
\boxed{\log F_H=h_3+O(5).}
\tag{2.3}
$$

The integral lower-central quotients of the free pro-$3$ group are
torsion-free $\mathbf Z_3$-modules, so vanishing after extension to
$\mathbf Q_3$ implies integral $3$-adic vanishing.  Comparing (0.3) and
(2.3) gives

$$
u:=\pi_3(f_0)^{-1}F_H\in\gamma_5F_2^{(3)}.
\tag{2.4}
$$

## 3. Restore the exact finite mark

Write

$$
A=G_{36}\times PSL(2,8).
\tag{3.1}
$$

Since $|A^{\rm ab}|=16$, $A$ has no nontrivial $3$-group quotient.  V17
Lemma 2.1 therefore proves

$$
\ker(q_A)\twoheadrightarrow F_2^{(3)}.
\tag{3.2}
$$

The element $u$ in (2.4) is a commutator.  V17 Corollary 2.2 refines
(3.2) to give

$$
c\in\ker q,\qquad \pi_3(c)=u.
\tag{3.3}
$$

Let $e_3\in\widehat{\mathbf Z}$ be the primary idempotent with $3$-adic
coordinate $1$ and every other primary coordinate $0$, and put

$$
d=c^{e_3}.
\tag{3.4}
$$

Continuous homomorphisms commute with profinite powering, so

$$
q(d)=1,\qquad \pi_3(d)=u.
\tag{3.5}
$$

Moreover $d\in[\widehat F_2,\widehat F_2]$.  Indeed, its prime-to-three
abelianization is killed by $e_3$, while its $3$-adic abelianization is
the abelianization of the commutator $u$ and is zero.

Define

$$
\boxed{f_{(3)}=f_0d.}
\tag{3.6}
$$

Then $f_{(3)}$ is a profinite commutator word, (3.5) preserves its exact
R07 mark, and

$$
\pi_3(f_{(3)})=\pi_3(f_0)u=F_H.
\tag{3.7}
$$

Equations (1.4), (2.3), and (3.7) prove (0.4).

## 4. All-degree 3-primary consequence

This paragraph concerns one particular compatible branch, not every
independently chosen solved prefix.  Start with the class-four prefix $f_0$
and choose all later $3$-adic corrections recursively so that the resulting
prefix agrees with $F_H$ through the degree already constructed.  If it has
been matched through degree $r-1\geq4$, let $\beta_r$ be its first joint
residual.  The degree-$r$ difference from the exact solution $F_H$ supplies

$$
C_r\in\Lambda_r\otimes\mathbf Z_3,\qquad
\mathcal D_r(C_r)=-\beta_r
\quad\text{over }\mathbf Z_3.
\tag{4.1}
$$

V32 proves

$$
M_r(q)\otimes\mathbf Z_3
=
\Lambda_r\otimes\mathbf Z_3
\qquad(r\geq2),
\tag{4.2}
$$

and v40 identifies the possible integral quotient exactly with the finite
lower-central factor of $Q$.  Hence (4.1) has a marked-kernel $3$-adic
correction at every degree:

$$
\boxed{
[\beta_r]_{(3)}=0
\quad\text{for every }r\geq5.}
\tag{4.3}
$$

This conclusion includes filtered affine and nonlinear terms: they are
already present in the exact group element $F_H$.  Thus it does not make the
false identification $\beta_r=\mathcal D_r(F_r)$ which v34 withdrew.
It is an existence assertion for the recursively chosen $F_H$ branch; it
does not claim that an arbitrary earlier choice of a solved prefix extends.

The task-162 computations of $\mathcal D_5$, $\mathcal D_6$, and the
literal affine residual remain useful for producing short discrete words
and independent finite certificates.  They are no longer logically needed
to prove the existence of a compatible $3$-adic lower-central branch.

## 5. Boundary

The word $f_{(3)}$ is guaranteed to satisfy the original GT relations only
after projection to the pro-$3$ braid groups.  Its values in nonnilpotent
finite groups, in particular $PSL(2,8)$-bearing B4 windows, are not
controlled by (0.4).  V18 controls all finite quotients without an
$S=PSL(2,8)$ composition factor by a different formation argument; v39
shows that the remaining global promotion is membership in
$\mathcal K_S^{GT}$.

No original profinite cofinal lift, fake certificate, or Ihara witness is
asserted here.
