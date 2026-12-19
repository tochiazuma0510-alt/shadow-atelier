# R07 induced-block dovetail selector v70

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.
This note gives a correction-only theorem for an **induced block** of the
actual relative deformation problem.  It also identifies exactly which
fixed characteristic-three Jordan blocks can carry the residual cyclic
class.  The theorem is not yet an all-stage R07 lift: the remaining
load-bearing input is the comparison which makes the literal
A.13--A.15/A.18 correction complex an induced block.

The point is that a chief series can expose a nonzero class on a proper
subquotient even when the larger three-coset block containing that
subquotient is relatively acyclic.  The correct uniform move is then to
correct the whole block before refining it.

## 1. Relative Shapiro injectivity for a complex

Let $X$ be a finite group, $A\le X$, $k$ a field, and let
$D^\bullet$ be a bounded complex of finite-dimensional $kA$-modules.  Put

$$
C^\bullet=\operatorname{Ind}_A^X D^\bullet
=kX\otimes_{kA}D^\bullet .
\tag{1.1}
$$

Choose the identity coset as the first coset.  Restriction to $A$ has an
$A$-equivariant chain projection

$$
\pi_1:\operatorname{Res}_A^X C^\bullet\longrightarrow D^\bullet,
\qquad
\pi_1(x\otimes d)=
\begin{cases}
xd,&x\in A,\\
0,&xA\ne A.
\end{cases}
\tag{1.2}
$$

Write $\mathbb H^j(G,-)$ for group hypercohomology, computed from the
standard bar resolution and the displayed coefficient complex.

### Theorem 1.1 (RELATIVE-INDUCED-BLOCK)

For every $j$, the composite

$$
\mathbb H^j(X,C^\bullet)
\xrightarrow{\operatorname{Res}}
\mathbb H^j\!\left(A,\operatorname{Res}_A^X C^\bullet\right)
\xrightarrow{(\pi_1)_*}
\mathbb H^j(A,D^\bullet)
\tag{1.3}
$$

is the Shapiro isomorphism.  In particular

$$
\boxed{
\ker\!\left(
\mathbb H^j(X,C^\bullet)
\longrightarrow
\mathbb H^j\!\left(A,\operatorname{Res}_A^X C^\bullet\right)
\right)=0.}
\tag{1.4}
$$

Thus an obstruction class on an induced block whose identity-coset Shapiro
component is zero on the arithmetic stabilizer $A$ is already zero over
$X$.  Vanishing of the full restriction is a sufficient, but stronger,
hypothesis.

#### Proof

For finite-index subgroups, induction and coinduction are naturally
isomorphic.  Degreewise Shapiro adjunction therefore identifies the bar
double complex for the left side of (1.3) with the bar double complex for
$\mathbb H^j(A,D^\bullet)$.  Under the coset decomposition with $A$ first,
the cochain map realizing this adjunction is restriction followed by the
identity-coset projection (1.2).  Totalizing the bounded double complexes
gives (1.3).  Since the composite is an isomorphism, a class killed by the
first arrow is zero. $\square$

This is a statement about a complete coefficient **complex**, not a claim
that the two hexagons and pentagon are three entries in one ordinary
coefficient module.  It therefore does not make the typing error excluded
by the joint-cocycle audit.

## 2. The index-three block and an explicit cyclic contraction

Take

$$
X=S_3=\langle r,s\mid r^3=s^2=1,\ srs=r^{-1}\rangle,
\qquad A=\langle s\rangle,
\qquad k=\mathbf F_3.
\tag{2.1}
$$

For a $kA$-module $W$, let

$$
M=\operatorname{Ind}_A^X W.
\tag{2.2}
$$

On restriction to $R=\langle r\rangle$, the three cosets give

$$
\operatorname{Res}_R^X M\cong kR\otimes_k W.
\tag{2.3}
$$

Hence it is free over $kR$.  Put

$$
J=r-1,
\qquad N=1+r+r^2=J^2
\quad\text{in }kR.
\tag{2.4}
$$

Writing $e_i=r^ie_0$, the two positive-degree maps in the periodic cyclic
resolution have the following literal right inverses on their images:

$$
\nu\bigl(c(e_0+e_1+e_2)\bigr)=ce_0,
\qquad N\nu=1\text{ on }M^R,
\tag{2.5}
$$

and, for $v=v_0e_0+v_1e_1+v_2e_2$ with
$v_0+v_1+v_2=0$,

$$
\mu(v)=0e_0-v_1e_1+v_0e_2,
\qquad J\mu(v)=v.
\tag{2.6}
$$

The coefficients may lie in $W$; the same formulas apply componentwise.
Because $2$ is invertible in $k$, the Reynolds operator

$$
e_A=\frac{1+s}{2}=2(1+s)
\tag{2.7}
$$

normalizes the cyclic contraction to the $A$-compatible one.  In degree
two, after the standard $A$-average normalization, an invariant residual
$c(e_0+e_1+e_2)$ is killed explicitly by

$$
e_A(ce_0).
\tag{2.8}
$$

### Corollary 2.1 (THREE-COSET-CORRECTION)

For every $j>0$,

$$
H^j(S_3,\operatorname{Ind}_{C_2}^{S_3}W)=0.
\tag{2.9}
$$

More generally, Theorem 1.1 gives zero relative kernel for an induced
complex even when the arithmetic stabilizer has nonzero cohomology.

#### Proof

Shapiro identifies the left side of (2.9) with $H^j(C_2,W)$, which is zero
because $2$ is invertible in $\mathbf F_3$.  Equations (2.5)--(2.8) are the
corresponding explicit contraction on the normal $C_3$ direction. $\square$

## 3. Why a nonzero chief cohomology group is not yet a wall

As an $\mathbf F_3C_3$-module,

$$
\mathbf F_3[C_3]\cong \mathbf F_3[J]/(J^3)
\tag{3.1}
$$

has the radical filtration

$$
0<J^2M<JM<M.
\tag{3.2}
$$

The whole block is free and has no positive cohomology.  Its proper
subquotients can nevertheless have a nonzero $H^2$ **group**.  Nonvanishing
of that group does not say that the actual A.18 obstruction class is
nonzero.  If the actual filtered correction complex and class come from the
induced block, the block contraction constructs one correction and its
images solve every registered intermediate quotient.

A complete, typed nonzero obstruction at an intermediate quotient cannot
be bypassed: every finer solution would project to a solution there.  Such
an obstruction would instead prove that the proposed induced-block typing,
class comparison, or admissibility condition fails.  The dividend of the
block theorem is therefore a proof that the **actual class is zero**, not a
license to skip an empty finite fibre.

## 4. Exact fixed-factor calculation for C9/C3

The same phenomenon explains the fixed-factor residue left in v68--v69.
Let

$$
P=C_9=\langle g\rangle,
\qquad H=\langle g^3\rangle,
\qquad k=\mathbf F_3,
\tag{4.1}
$$

and let $U$ be the action of $g$ on a finite $kP$-module $V$.  Put
$J=U-1$.  Since $U^9=1$,

$$
J^9=0,
\qquad
N_P=1+U+\cdots+U^8=J^8,
\qquad
N_H=1+U^3+U^6=J^6.
\tag{4.2}
$$

The cyclic formulas give

$$
H^2(P,V)=\ker J/J^8V,
\qquad
H^2(H,V)=\ker J^3/J^6V.
\tag{4.3}
$$

Restriction sends an invariant representative $v$ to the same $v$.
Consequently

$$
\boxed{
\ker\!\left(H^2(C_9,V)\to H^2(C_3,V)\right)
=\frac{\ker J\cap J^6V}{J^8V}.}
\tag{4.4}
$$

Let $J_\ell=k[J]/(J^\ell)$ denote one indecomposable block,
$1\le\ell\le9$.

### Theorem 4.1 (C9-FIXED-JORDAN)

For one Jordan block,

$$
\ker\!\left(H^2(C_9,J_\ell)\to H^2(C_3,J_\ell)\right)
\cong
\begin{cases}
k,&\ell=7\text{ or }8,\\
0,&\ell\in\{1,2,3,4,5,6,9\}.
\end{cases}
\tag{4.5}
$$

Thus the fixed characteristic-three existence obstruction is supported
exactly on length-seven and length-eight blocks.  The full regular block
$k[C_9]\cong J_9$ is safe.

#### Proof

On $J_\ell$, $\ker J$ is the one-dimensional bottom line.  It meets
$J^6J_\ell$ only when $\ell\ge7$.  For $\ell=7,8$, the denominator
$J^8J_\ell$ is zero, leaving that line.  For $\ell=9$,
$J^8J_9=\ker J$, so the line is killed.  The remaining lengths have zero
numerator.  This is exactly (4.5). $\square$

For a direct sum, (4.4) splits blockwise.  Hence the relative $H^2$ kernel
has dimension equal to the number of $J_7$ and $J_8$ summands.  This is a
complete calculation, not a search.

### Corollary 4.2 (FIXED-RANK-SELECTOR)

Without computing a Jordan basis, put $r_i=\operatorname{rank}(J^i)$.
Then

$$
\boxed{
\dim_k\ker\!\left(H^2(C_9,V)\to H^2(C_3,V)\right)
=r_6-r_7-r_8.}
\tag{4.6}
$$

In particular the fixed block is correction-only precisely when

$$
r_6-r_7=r_8.
\tag{4.7}
$$

If an invariant residual $\beta$ is known to vanish after restriction,
then $\beta\in\ker J\cap J^6V$.  Under (4.7), solve the single linear system

$$
J^8u=\beta
\tag{4.8}
$$

and use the first solution in the fixed basis.  If (4.8) is inconsistent,
a left-nullspace row $\lambda J^8=0$ with $\lambda(\beta)\ne0$ is a complete
ordinary-relative-$H^2$ obstruction certificate.

#### Proof

The numerator of (4.4) is the kernel of
$J:J^6V\to J^7V$.  Its dimension is $r_6-r_7$.  The denominator $J^8V$
has dimension $r_8$ and lies in that kernel because $J^9=0$.  This proves
(4.6)--(4.7).  Equality in (4.7) identifies the numerator with $J^8V$, so
(4.8) gives the correction.  The standard finite-dimensional
left-nullspace alternative gives the negative certificate. $\square$

## 5. The typed A.18 block predicate

The preceding algebra applies to the R07 correction problem only under the
following explicit comparison.  It is deliberately stronger and more
accurate than identifying the residual triple with one ordinary cocycle.

### Predicate A18-IND-BLOCK

For a consecutive finite block below a row-9 prefix:

1. the full generator/gauge, two-hexagon, ordered five-coface pentagon,
   coface-compatibility, and relation-syzygy data form a bounded typed
   deformation complex $C^\bullet$;
2. before the desired fine lift is assumed, the coarse shadow group $X$
   and its arithmetic stabilizer $A$ act on this complex, preserving the
   five printed A.18 maps, and there is an $X$-chain isomorphism
   $$
   C^\bullet\cong\operatorname{Ind}_A^X D^\bullet;
   \tag{5.1}
   $$
3. the literal relation residual defines
   $[\omega]\in\mathbb H^2(X,C^\bullet)$, and the known arithmetic lift
   makes its identity-coset Shapiro component
   $(\pi_1)_*\operatorname{Res}_A^X[\omega]$ zero;
4. a total-degree-one cochain killing $[\omega]$ transports to one common
   literal correction word and preserves the row-9 mark, reduction,
   charming, onto, and representative independence.

Condition 4 forbids using three unrelated corrections for the two
hexagons and pentagon.

The words **before the desired fine lift is assumed** are load-bearing.
An action obtained only from the already liftable subgroup
$I_K\le X$ cannot be extended to $X$ by assuming the conclusion.  The
$X$-chain action must be built independently from the literal free/PaB
substitutions and proved to preserve the chosen coefficient block.  This is
the non-circular action gate.

### Theorem 5.1 (INDUCED-BLOCK-DOVETAIL-SELECTOR)

At every edge satisfying `A18-IND-BLOCK`, there is a deterministic
correction-only selector.  With fixed bar bases, coset order, and word
order, it is obtained by:

1. applying the inverse Shapiro cochain map and the identity-coset
   projection;
2. inserting the arithmetic null-cochain;
3. applying the standard Shapiro chain homotopy (equivalently, the finite
   ordered back-substitution; in the three-coset cyclic block use
   (2.5)--(2.8));
4. taking the first resulting admissible literal word and replaying every
   B4 gate.

The selector never returns an obstruction on this block.

#### Proof

By condition 3, the image of $[\omega]$ under the composite (1.3) is zero.
That composite is an isomorphism, so $[\omega]=0$.  The Shapiro cochain maps
and homotopy give a total-degree-one preimage in a finite based complex.
Condition 4 turns that preimage into a legal common-word correction.  The
final replay is therefore positive; the fixed ordering makes the choice
deterministic.
$\square$

### Proposition 5.2 (FINITE INDUCED-BLOCK CERTIFICATE)

The induction clause (5.1) has a finite rank certificate.  Suppose an
actual $X$-action by chain maps on $C^\bullet$ and an $A$-stable subcomplex
$D^\bullet\le\operatorname{Res}_A^X C^\bullet$ have been serialized.  Fix a
left-coset transversal $T$ for $X/A$ and define in every degree

$$
\Xi_q:\bigoplus_{t\in T}D^q\longrightarrow C^q,
\qquad (d_t)_{t\in T}\longmapsto\sum_{t\in T}t(d_t).
\tag{5.2}
$$

If every $\Xi_q$ is an isomorphism, then the maps $\Xi_q$ assemble to the
$X$-chain isomorphism (5.1).  Conversely, the canonical induced-block map
has exactly this form.  Thus `A18-IND-BLOCK` reduces, before side-gate
admissibility, to:

1. literal $X$-action and $A$-stability checks;
2. full-rank checks for the finitely many matrices $\Xi_q$;
3. commutation with every differential, five A.18 cofaces, and syzygy map;
4. the identity-coset obstruction and arithmetic null-cochain comparison.

#### Proof

The universal $X$-map
$kX\otimes_{kA}D^q\to C^q$, $x\otimes d\mapsto x(d)$, is represented by
$\Xi_q$ after choosing $T$.  Full rank makes it an isomorphism.  Since the
$X$-action is by chain maps and $D^\bullet$ is a subcomplex, these
isomorphisms commute with the differentials.  The converse is the standard
coset decomposition of an induced module. $\square$

This proposition isolates the first missing datum cleanly.  Abstract
knowledge of the three cosets is insufficient; one needs the literal,
non-circular $X$-action on the full typed A.18 complex.  An action defined
only for elements already known to lift does not satisfy the proposition.
Once the independent action is present, the induced-block assertion is a
finite exact rank calculation rather than an unbounded word search.

## 6. Safe blocks and the remaining all-stage theorem

Define a prefix to be **induced-block safe** if its next possibly bad
characteristic-three section can be taken as one consecutive block
satisfying `A18-IND-BLOCK`.  Theorem 5.1 gives a local implication

$$
\text{induced-block safe prefix}
\Longrightarrow
\text{a corrected child across that whole block}.
\tag{6.1}
$$

The dovetail rule is:

1. retain the filtration and the full induced $J_3$ or $J_9$ structure in
   the same typed correction diagram;
2. apply the block selector once;
3. project that same correction to every required intermediate isolated
   level and replay all literal gates there;
4. reject the induced-block predicate if any projected replay fails.

This supplies a mathematical mechanism by which the **possible** fixed
sign/Jordan class is forced to be zero, while respecting every intermediate
finite quotient.  It does not prove that every actual R07 future block has
the induced form (5.1).  In particular, the repository still lacks the
actual theta/tau/A.18 comparison on all cofinal coupled edges.  Therefore
the exact current boundary is

$$
\boxed{
\begin{array}{l}
\text{moving factor orbit: correction-only (v69),}\\
\text{fixed induced block: correction-only (this note),}\\
\text{fixed non-induced block or missing A.18 comparison: open.}
\end{array}}
\tag{6.2}
$$

No Ihara counterexample or 972 witness is declared here.

CAMPAIGN_STATUS: INDUCED-BLOCK RELATIVE CORRECTION PAPER_PROOF

CAMPAIGN_STATUS: C9 FIXED J7/J8 SUPPORT CLASSIFIED

CAMPAIGN_STATUS: ACTUAL ALL-EDGE A18-IND-BLOCK TYPING OPEN

CAMPAIGN_STATUS: UNIFORM ALL-STAGE CORRECTION-ONLY TOTALITY OPEN
