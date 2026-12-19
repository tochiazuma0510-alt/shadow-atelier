# Relative GT formation coset v39

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

Let

$$
S=PSL(2,8),\qquad
\Pi_S=
\ker\left(\widehat F_2\longrightarrow F_2^{\mathcal C_S}\right),
\tag{0.1}
$$

where $\mathcal C_S$ is the class of finite groups with no composition
factor isomorphic to $S$.  The free-group formation theorem v37 gives
exact finite value domains for words in $\Pi_S$, but an arbitrary such
word need not preserve the GT equations.

This note isolates the missing condition.  Inside the original profinite
GT group put

$$
\boxed{
\mathcal K_S^{GT}
:=
\{(0,w)\in\widehat{GT}:w\in\Pi_S\}.}
\tag{0.2}
$$

Then $\mathcal K_S^{GT}$ is a closed normal subgroup of $\widehat{GT}$.
For every base point $g=(m,F)\in\widehat{GT}$,

$$
\boxed{
g\mathcal K_S^{GT}
=
\{(m,Fu)\in\widehat{GT}:u\in\Pi_S\}.}
\tag{0.3}
$$

Thus the all-relation zero set inside the relative-formation word coset is
itself one exact GT-group coset.  The free formation separation of v18
constructs the ambient word fibre $F\Pi_S$; the still-load-bearing step is
membership in (0.3).

## 1. GT multiplication and the characteristic kernel

Use the paper multiplication convention

$$
(m_1,f_1)(m_2,f_2)
=
\left(2m_1m_2+m_1+m_2,
f_1E_{m_1,f_1}(f_2)\right).
\tag{1.1}
$$

For an original GT element $g=(m,f)$, the associated map
$E_g=E_{m,f}$ is an automorphism of $\widehat F_2$.  The subgroup $\Pi_S$
is characteristic in $\widehat F_2$: every automorphism permutes the
continuous maps to finite groups in $\mathcal C_S$, hence preserves the
intersection of their kernels.  Therefore

$$
E_g(\Pi_S)=\Pi_S
\qquad(g\in\widehat{GT}).
\tag{1.2}
$$

Reduction of the word coordinate modulo $\Pi_S$ is consequently compatible
with (1.1).  It defines a continuous homomorphism

$$
\operatorname{red}_{\mathcal C_S}:\widehat{GT}\longrightarrow
\widehat{GT}^{\mathcal C_S}_{\rm coord},
\qquad
(m,f)\longmapsto(m,\overline f),
\tag{1.3}
$$

where the target means the image of $\widehat{GT}$ in the corresponding
pair group over $F_2^{\mathcal C_S}$; no independent identification of
that image is assumed.

### Theorem 1.1 (REL-GT-KERNEL)

The group in (0.2) is exactly

$$
\mathcal K_S^{GT}=\ker(\operatorname{red}_{\mathcal C_S}).
\tag{1.4}
$$

In particular it is a closed normal subgroup of $\widehat{GT}$.

#### Proof

An element maps to the identity coordinate precisely when its integer
coordinate is $0$ and its word coordinate maps to $1$ in
$F_2^{\mathcal C_S}$, equivalently when the word lies in $\Pi_S$.
Continuity gives closedness, and a homomorphism kernel is normal. $\square$

This proof also avoids a possible coordinate error: normality is not being
inferred from plain multiplication of the word coordinates, which is not
the GT group law.

## 2. Exact relative coset

Fix

$$
g=(m,F)\in\widehat{GT}.
\tag{2.1}
$$

For $h=(0,w)\in\mathcal K_S^{GT}$, (1.1) gives

$$
gh=(m,F E_g(w)).
\tag{2.2}
$$

By (1.2), $u=E_g(w)$ lies in $\Pi_S$.  This proves one inclusion in
(0.3).

Conversely, suppose

$$
g'=(m,Fu)\in\widehat{GT},qquad u\in\Pi_S.
\tag{2.3}
$$

The element $h=g^{-1}g'$ has integer coordinate $0$.  Comparing (2.2) with
(2.3), its word coordinate is

$$
w=E_g^{-1}(u)\in\Pi_S
\tag{2.4}
$$

by (1.2).  Hence $h\in\mathcal K_S^{GT}$ and $g'=gh$.  We have proved:

### Theorem 2.1 (REL-GT-COSET)

For every $g=(m,F)\in\widehat{GT}$,

$$
\boxed{
g\mathcal K_S^{GT}
=
\widehat{GT}\cap
\bigl(\{m\}\times F\Pi_S\bigr).}
\tag{2.5}
$$

Equivalently, a literal relative word $Fu$ with $u\in\Pi_S$ satisfies all
original GT equations and side gates if and only if

$$
\boxed{(0,E_g^{-1}(u))\in\mathcal K_S^{GT}.}
\tag{2.6}
$$

The right side includes the two hexagons, ordered pentagon, and
automorphism gate by the definition of $\widehat{GT}$.  It is therefore
strictly stronger than the free-word condition $u\in\Pi_S$.

## 3. Application to the arithmetic relative-dihedral base point

Let

$$
g_e=(\widehat m_e,F_e)=\operatorname{Ih}(\sigma_e)
\in\widehat{GT}
\tag{3.1}
$$

be the arithmetic dihedral base point of v18.  Let $a_e$ denote R07 or
R40 in the fixed marked B3 shadow.  V18 constructs $u_e\in\Pi_S$ such
that

$$
q(F_eu_e)=q(a_e).
\tag{3.2}
$$

Theorem 2.1 gives the exact promotion gate:

$$
\boxed{
(\widehat m_e,F_eu_e)\in\widehat{GT}
\iff
(0,E_{g_e}^{-1}(u_e))\in\mathcal K_S^{GT}.}
\tag{3.3}
$$

More generally, do not fix the v18 choice.  The complete set of relative
Ihara-witness candidates over the prescribed marked correction fibre is

$$
\left\{
g_eh:
h\in\mathcal K_S^{GT},\quad
q\bigl(F_eE_{g_e}(w_h)\bigr)=q(a_e)
\right\},
\tag{3.4}
$$

where $h=(0,w_h)$.  Unlike a search over all $u\in\Pi_S$, every point of
(3.4) already satisfies every original GT relation.

If $a_e$ is one of the pinned nonarithmetic rows, any point of (3.4) is an
Ihara non-surjectivity witness: its marked image is outside the arithmetic
image although the point belongs to $\widehat{GT}$.

The explicit K2 word

$$
f_{07}=\chi_{07}u_{07},
\qquad
\chi_{07}=[x,y][y,z]^{-1},
\tag{3.5}
$$

from v4 specifies the desired finite coordinate in (3.4).  It does not by
itself prove that this coordinate is reached by $\mathcal K_S^{GT}$; this
is exactly the cofinal B4 lifting problem, now expressed as one subgroup
image problem.

## 4. Finite images and automatic raw compatibility

Let

$$
\rho_n:\widehat{GT}\longrightarrow X_n
\tag{4.1}
$$

be any cofinal inverse system of finite original GT-shadow maps, and put

$$
P_n=\rho_n(\widehat{GT}),
\qquad
K_n=\rho_n(\mathcal K_S^{GT})\triangleleft P_n.
\tag{4.2}
$$

For every transition $X_{n+1}\to X_n$ one has

$$
\boxed{K_{n+1}\twoheadrightarrow K_n.}
\tag{4.3}
$$

Indeed both groups are images of the same compact group
$\mathcal K_S^{GT}$.  The relative solution set above the base point is
the finite coset

$$
\rho_n(g_e)K_n.
\tag{4.4}
$$

Thus compatibility is automatic after one has identified the *global
image groups* $K_n$.  This does not assert that the larger locally defined
sets obtained by solving only the relations visible at level $n$ have
surjective transitions; those local sets may contain shadows which die at
later levels.

### Corollary 4.1 (finite target criterion)

For a target $a\in X_n$ with the same pro-$\mathcal C_S$ coordinate as
$\rho_n(g_e)$,

$$
\boxed{
a\in\rho_n(g_e)K_n
\iff
\rho_n(g_e)^{-1}a\in K_n.}
\tag{4.5}
$$

This is a subgroup-membership test, not an independent selection of the
five coface correction values.

## 5. Prime-index propagation at the 972 roof

Let $X$ be the fixed roof group and let

$$
A=\operatorname{Im}(G_{\mathbf Q}\stackrel{\operatorname{Ih}}\longrightarrow X),
\qquad
P=\operatorname{Im}(\widehat{GT}\longrightarrow X).
\tag{5.1}
$$

Assume the pinned premises

$$
A\leq P\leq X,qquad [X:A]=3.
\tag{5.2}
$$

Then Lagrange gives the exact dichotomy

$$
\boxed{P=A\quad\text{or}\quad P=X.}
\tag{5.3}
$$

No normality inference from index three is used here.  If one element of
the relative coset (3.4) has roof image outside $A$, then $P\ne A$ and
therefore $P=X$.  Under the authenticated $|X|=972$, $|A|=324$ and
outside-row classifier, this promotes one relative witness to all $648$
outside rows being genuine nonarithmetic shadows.

Conversely, failure of one chosen local relative word, or emptiness of the
restricted $\Pi_S$ branch, does not imply $P=A$: other GT elements need
not lie in that restricted formation coset.

## 6. Exact remaining statement

For R07, the positive theorem still required is

$$
\boxed{
\rho_{K2}(g_{07})^{-1}R07
\in
\rho_{K2}(\mathcal K_S^{GT}).}
\tag{6.1}
$$

Equivalently, one must construct $h\in\mathcal K_S^{GT}$ whose finite K2
coordinate is the relative class specified by
$f_{07}=\chi_{07}u_{07}$.  V37 makes every finite *free-word* correction
fibre exact; v38 makes the commutator gate automatic; the present note
shows that all remaining relation and compatibility conditions amount to
membership in the single profinite subgroup $\mathcal K_S^{GT}$.

Equation (6.1) is not proved here.  Hence no cofinal lift, fake
certificate, or Ihara witness is asserted in this note.
