# R07 marked residual head and first kernel layer v49

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`,
`cross_checked=false`.

This note combines the exact formation fibre of v37--v38 with the pinned
R07 marked quotient.  It identifies the first non-solvable head exactly
and strengthens the different-simple-type cutoff immediately below that
head.

Put

$$
S=PSL(2,8),\qquad Q_0=D\times S,
\tag{0.1}
$$

where $D=G_{36}\times C_3$ has no $S$ composition factor.  In every
finite joint word/coface image above $Q_0$, the relative formation
residual has the exact marked head

$$
\boxed{R/C\cong S.}
\tag{0.2}
$$

Thus the first $S$-head is not an unregistered search direction: its
coset is fixed by the prescribed R07 correction.  At the four-forget
base component it already satisfies the literal pentagon by v19.  The
first new obstruction lies below the marked kernel $C$.

Immediately below this head, a different nonabelian simple type can be
active only if it occurs at least nine times:

$$
\boxed{V=T^t,\quad T\not\cong S,\quad V\text{ active}
\quad\Longrightarrow\quad t\ge9.}
\tag{0.3}
$$

The earlier general bound in v35 was $t\ge7$.  The improvement to nine
uses the fact that the actual quotient acting here is the pinned copy of
$S$, which contains an element of order nine.

## 1. The marked residual head is exactly one copy of $S$

Let

$$
\Psi:\widehat F_2\twoheadrightarrow H
\tag{1.1}
$$

be any finite joint image which includes the marked projection

$$
\pi_0:H\twoheadrightarrow Q_0=D\times S.
\tag{1.2}
$$

Write

$$
R=R_S(H),\qquad C=R\cap\ker\pi_0.
\tag{1.3}
$$

### Theorem 1.1 (MARKED-S-HEAD)

There is an exact sequence

$$
\boxed{
1\longrightarrow C\longrightarrow R
\stackrel{\pi_0}{\longrightarrow}1\times S
\longrightarrow1.}
\tag{1.4}
$$

In particular $R/C\cong S$, and $C$ is a maximal proper $H$-normal
subgroup of $R$.

#### Proof

Formation residuals commute with epimorphic images, as in v37:

$$
\pi_0(R_S(H))=R_S(Q_0).
\tag{1.5}
$$

Because $D$ has no $S$ composition factor and the second factor is the
simple group $S$,

$$
R_S(D\times S)=1\times S.
\tag{1.6}
$$

The kernel of the restriction $\pi_0|_R$ is exactly (1.3), proving
(1.4).  Any $H$-normal subgroup strictly between $C$ and $R$ would give
a nontrivial proper normal subgroup of $R/C\cong S$, which is impossible.
$\square$

### Corollary 1.2 (the prescribed raw head fibre)

For the relative correction value $\delta\in S$, the exact v37 fibre is

$$
\{r\in R:\pi_0(r)=(1,\delta)\}=r_\delta C
\tag{1.7}
$$

for any one $r_\delta$ above $(1,\delta)$.  Hence the marked simple-head
coordinate is fixed, and every further raw choice is in $C$.

This is a raw common-word statement, not yet a relation statement.  For
the pinned four-forget quotient, v19 supplies a representative whose four
B3 restrictions and literal A.18 pentagon are already satisfied.  Thus,
after that base component has been chosen, every genuinely new coupled
refinement problem is a lift inside the kernel $C$.

## 2. An order-nine certificate for the permutation degree

### Lemma 2.1

The group $S=PSL(2,8)$ contains an element of order nine.  Consequently

$$
S\hookrightarrow\mathfrak S_t\quad\Longrightarrow\quad t\ge9.
\tag{2.1}
$$

#### Proof

View $\mathbf F_{64}$ as a two-dimensional vector space over
$\mathbf F_8$.  Multiplication by a norm-one element gives an element of
$SL_2(8)$.  The norm-one subgroup has order

$$
\frac{64-1}{8-1}=9.
\tag{2.2}
$$

In characteristic two the centre of $SL_2(8)$ is trivial, so its image in
$PSL_2(8)$ still has order nine.

If $S$ embeds in $\mathfrak S_t$, the image of this element has order
nine.  A permutation whose order is divisible by $9$ must have a cycle
whose length is divisible by $9$; this is impossible for $t\le8$.
$\square$

The natural action on $\mathbf P^1(\mathbf F_8)$ has degree nine, so the
bound is sharp, although sharpness is not needed below.

## 3. A different simple kernel needs at least nine factors

Consider an extension

$$
1\longrightarrow V=T^t\longrightarrow E
\longrightarrow S\longrightarrow1,
\tag{3.1}
$$

where $T$ is nonabelian finite simple.  Conjugation gives the outer action

$$
\overline\theta:S\longrightarrow
\operatorname{Out}(V)
=\operatorname{Out}(T)^t\rtimes\mathfrak S_t.
\tag{3.2}
$$

### Lemma 3.1 (trivial outer action splits off the kernel)

If $\overline\theta$ is trivial, then

$$
E\cong V\times S.
\tag{3.3}
$$

#### Proof

Put $C_E=C_E(V)$.  Since $V$ is centreless,

$$
V\cap C_E=1.
\tag{3.4}
$$

Triviality of the outer action says that for every $e\in E$ there is
$v\in V$ such that $e$ and $v$ induce the same automorphism of $V$.
Then $ev^{-1}\in C_E$, so $E=VC_E$.  Equations (3.4) and
$[V,C_E]=1$ make this an internal direct product.  Projection to $E/V=S$
restricts to an isomorphism $C_E\cong S$. $\square$

If $T\not\cong S$, the factor $V=T^t$ in (3.3) is outside the
$S$-formation residual: indeed

$$
R_S(V\times S)=1\times S.
\tag{3.5}
$$

Thus an active different-simple-type kernel forces
$\overline\theta\ne1$.

### Theorem 3.2 (FIRST-KERNEL-NONABELIAN)

Assume $T\not\cong S$ and that $V$ in (3.1) is contained in the
$S$-formation residual of $E$.  Then

$$
\boxed{t\ge9.}
\tag{3.6}
$$

#### Proof

By Lemma 3.1 and (3.5), the outer action (3.2) is nontrivial.  Its kernel
is normal in the simple group $S$, so $\overline\theta$ is injective.

The Schreier theorem makes $\operatorname{Out}(T)$ solvable.  Compose
(3.2) with the permutation projection to $\mathfrak S_t$.  If its kernel
were all of $S$, the injective image of $S$ would lie in the solvable
group $\operatorname{Out}(T)^t$, impossible.  Simplicity again shows that
the permutation projection is injective.  Lemma 2.1 now gives $t\ge9$.
$\square$

### Corollary 3.3 (improved immediate size cutoff)

Every nonabelian finite simple group has order at least $60$.  Hence an
active different-simple-type factor immediately below the marked $S$ head
has

$$
|V|\ge60^9=10\,077\,696\,000\,000\,000.
\tag{3.7}
$$

This is a structural cutoff for this immediate layer, not permission to
truncate the cofinal universe by order.

## 4. The complete first-kernel trichotomy

Let $V$ be a chief kernel immediately below the marked head (1.4), after
quotienting all lower terms.  Then exactly the following types remain.

1. **Central elementary-abelian $V$.**  Since $S$ is perfect with trivial
   Schur multiplier, v36 gives $H^2(S,V)=0$.  The extension is
   $V\times S$, and $V$ is residual-inactive.
2. **Noncentral elementary-abelian $V$.**  Minimal normality gives
   $[V,E]=V\le E'$.  Thus the charming correction domain is all of $V$;
   the remaining ONE-STEP-REL problem is the joint linear system of v3.
3. **Nonabelian $V=T^t$.**  If $T=S$, v48 gives the exact
   $PSL(2,8)$-strip constraint system.  If $T\ne S$ and the layer is
   active, Theorem 3.2 forces $t\ge9$.

Therefore no central abelian layer and no small different-simple layer can
be the first genuine obstruction below the marked $S$ head.  The first
unresolved gate is either an active $\mathbf F_p[S]$-module, an
$S^t$ strip system, or a different-simple factor of the very large form
in (3.7).

## 5. Boundary toward the witness

Theorem 1.1 and v19 show why the pinned $PSL(2,8)$ coordinate itself is
not the missing B4 component: it is the fixed head, and the four-forget
base already realizes it.  The remaining obstruction is created only by
coupled refinements inside $C$.

The trichotomy in Section 4 reduces the first such chief step but does not
prove that its joint two-hexagon/pentagon equation is soluble.  In
particular, the cutoff (3.7) is not a nonexistence theorem, and v48 is a
finite normal form rather than an automatic absorption theorem.  No fake
certificate or Ihara witness is asserted here.

