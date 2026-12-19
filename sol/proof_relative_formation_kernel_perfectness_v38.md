# Relative formation-kernel perfectness v38

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

Put

$$
S=PSL(2,8)
\tag{0.1}
$$

and let $\mathcal C_S$ be the class of finite groups having no composition
factor isomorphic to $S$.  For the free profinite group
$\widehat F=\widehat{F(x,y)}$, write

$$
\Pi_S=
\ker\left(\widehat F\longrightarrow F^{\mathcal C_S}\right).
\tag{0.2}
$$

V37 proved that every finite epimorphic image of $\Pi_S$ is exactly the
$S$-formation residual.  The kernel has the stronger relative-perfectness
property

$$
\boxed{\Pi_S=\overline{[\Pi_S,\widehat F]}.}
\tag{0.3}
$$

Consequently, for every finite group $G$,

$$
\boxed{R_S(G)=[R_S(G),G]\leq G'.}
\tag{0.4}
$$

Thus every value in the exact relative correction domains of v37 is a
commutator-word value.  On the residual-supported branch, the commutator
part of charmingness is automatic globally, not merely after a separate
chief-layer test.

## 1. Relative perfectness of the profinite kernel

Let

$$
N=\overline{[\Pi_S,\widehat F]}.
\tag{1.1}
$$

Then $N$ is a closed normal subgroup of $\widehat F$ and $N\leq\Pi_S$.
In the quotient

$$
E=\widehat F/N,
\tag{1.2}
$$

the subgroup

$$
A=\Pi_S/N
\tag{1.3}
$$

is central and abelian, and

$$
E/A\cong F^{\mathcal C_S}.
\tag{1.4}
$$

### Lemma 1.1

The profinite group $E$ is pro-$\mathcal C_S$.

#### Proof

Let $E\twoheadrightarrow L$ be an arbitrary finite quotient, and let
$\overline A$ be the image of $A$ in $L$.  Then $\overline A$ is finite
abelian, while

$$
L/\overline A
\tag{1.5}
$$

is a finite quotient of $E/A\cong F^{\mathcal C_S}$ and therefore belongs
to $\mathcal C_S$.  Finite abelian groups belong to $\mathcal C_S$, and
$\mathcal C_S$ is closed under extensions.  Hence $L\in\mathcal C_S$.
This holds for every finite quotient $L$ of $E$, proving the assertion.
$\square$

### Theorem 1.2 (REL-PERFECT-KERNEL)

One has

$$
\Pi_S=\overline{[\Pi_S,\widehat F]}.
\tag{1.6}
$$

#### Proof

By Lemma 1.1, the quotient map $\widehat F\twoheadrightarrow E$ is a
pro-$\mathcal C_S$ quotient.  The kernel $\Pi_S$ of the maximal
pro-$\mathcal C_S$ quotient is contained in the kernel $N$ of this map.
Since $N\leq\Pi_S$ by construction, $N=\Pi_S$. $\square$

In particular, (1.6) implies the weaker inclusion
$\Pi_S\leq[\widehat F,\widehat F]$ from v37 Corollary 1.2.

## 2. Every finite residual is ambient-perfect

Let

$$
\psi:\widehat F\twoheadrightarrow G
\tag{2.1}
$$

be an epimorphism onto a finite two-generated group.  V37 gives

$$
\psi(\Pi_S)=R_S(G).
\tag{2.2}
$$

Taking the image of (1.6), and using finiteness to remove the closure,
gives

$$
R_S(G)
=\psi(\Pi_S)
=\psi\bigl(\overline{[\Pi_S,\widehat F]}\bigr)
=[R_S(G),G].
\tag{2.3}
$$

The same conclusion holds for an arbitrary finite group $G$, without a
generation hypothesis.

### Theorem 2.1 (RESIDUAL-AMBIENT-PERFECT)

For every finite group $G$,

$$
\boxed{R_S(G)=[R_S(G),G]\leq G'.}
\tag{2.4}
$$

#### Proof

Put $R=R_S(G)$ and $K=[R,G]$.  Then $K\triangleleft G$, $K\leq R$, and
$R/K$ is central in $G/K$, hence abelian.  There is an exact sequence

$$
1\longrightarrow R/K
\longrightarrow G/K
\longrightarrow G/R
\longrightarrow1.
\tag{2.5}
$$

By the definition of the residual, $G/R\in\mathcal C_S$.  Since
$R/K$ is abelian and $\mathcal C_S$ is extension-closed, (2.5) gives
$G/K\in\mathcal C_S$.  The defining minimality of $R$ therefore gives
$R\leq K$.  Thus $R=K$, and $K\leq G'$. $\square$

The second proof also shows that (2.4) is a formation-theoretic fact and
does not depend on a chosen two-generator presentation.

## 3. No residual quotient of inactive type

The preceding argument extends from abelian quotients to every quotient
which belongs to $\mathcal C_S$.

### Proposition 3.1 (NO-INACTIVE-HEAD)

Let $R=R_S(G)$ and let $N\triangleleft G$ with $N\leq R$.  If

$$
R/N\in\mathcal C_S,
\tag{3.1}
$$

then $N=R$.

#### Proof

The exact sequence

$$
1\longrightarrow R/N
\longrightarrow G/N
\longrightarrow G/R
\longrightarrow1
\tag{3.2}
$$

and extension closure give $G/N\in\mathcal C_S$.  Hence the defining
intersection for $R_S(G)$ gives $R\leq N$. $\square$

### Corollary 3.2 (residual head)

If $N$ is a maximal proper $G$-normal subgroup contained in $R_S(G)$,
then

$$
\boxed{R_S(G)/N\cong S^t}
\tag{3.3}
$$

for some $t\geq1$.

#### Proof

Maximality makes $R_S(G)/N$ a minimal normal subgroup of $G/N$, so it is
either elementary abelian or a direct power $T^t$ of a nonabelian simple
group $T$.  Proposition 3.1 excludes every possibility in
$\mathcal C_S$.  Therefore $T\cong S$. $\square$

This head statement is stronger than the size-bounded conclusion of v35,
but it applies to a different position in the chief series: a maximal
$G$-normal quotient of the whole residual.  It does not say that every
chief factor lying deeper inside $R_S(G)$ is an $S$-power; noncentral
abelian modules and other simple types can occur below the residual head.

## 4. Consequence for the exact relative solver

In the notation of v37, the correction-value subgroup which fixes a
coarse mark is

$$
C_Q=R_S(Q)\cap\ker(Q\to Q_0).
\tag{4.1}
$$

Every $c\in C_Q$ is the value of an element of
$\Pi_S\cap\ker q_0$.  By (1.6), that profinite element lies in the closed
commutator subgroup.  Equivalently, (2.4) puts every finite value in
$Q'$.  Therefore imposing

$$
f\in[\widehat F,
\widehat F]
\tag{4.2}
$$

does not shrink either the subgroup (4.1) or the prescribed affine coset
of v37 Theorem 3.3.

The remaining restrictions on that coset are precisely the literal two
hexagons, ordered pentagon, descent, and automorphism gate.  The theorem
does not assert that their common zero set is nonempty.  No cofinal lift,
fake certificate, or Ihara witness is claimed here.
