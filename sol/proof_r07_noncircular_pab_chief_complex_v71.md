# R07 non-circular PaB chief complex and forest selector v71

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

This note removes two sources of circularity from the all-stage correction
problem.

1. At an abelian chief layer, all prefix-conjugation actions used in the
   A.13--A.15/A.18 Jacobian are already determined by the **coarse** quotient.
   A successful fine GT lift is not needed to define them.
2. If the chief refinement is taken in the finite category of the whole
   arity-$3/4/5$ coface diagram, rather than separately in $PB_3$, $PB_4$,
   and $PB_5$, every coface descends at every stage by construction.

The note also gives the literal five-coface derivative and an explicit
middle-degree selector for every unit-labelled forest block.  It does not
claim that every actual R07 chief block is a forest block.  The remaining
load-bearing assertion is that the actual residual-bearing summand has this
form, or more generally lies in a split exact coface subcomplex, and that the
resulting word correction passes the side gates.

## 1. Canonical action before the desired lift exists

Let

$$
1\longrightarrow V\longrightarrow E\xrightarrow{\pi}Q\longrightarrow1
\tag{1.1}
$$

be an extension with $V$ abelian.  We write $V$ additively.

### Lemma 1.1 (COARSE-ACTION)

For $q\in Q$, choose any $\widetilde q\in E$ with
$\pi(\widetilde q)=q$ and put

$$
q\cdot v=\widetilde qv\widetilde q^{-1}.
\tag{1.2}
$$

This is independent of the chosen lift and makes $V$ a canonical $Q$-module.

#### Proof

Another lift has the form $a\widetilde q$ with $a\in V$.  Since $V$ is
abelian,

$$
(a\widetilde q)v(a\widetilde q)^{-1}
=a(\widetilde qv\widetilde q^{-1})a^{-1}
=\widetilde qv\widetilde q^{-1}.
$$

The action law follows by multiplying lifts. $\square$

In the chief situation, take $E=G/K$, $V=H/K$, and $Q=G/H$ for
$K\triangleleft H\triangleleft G$.  Thus every coarse prefix occurring in a
relation word acts on the next abelian factor before one knows whether the
coarse GT pair lifts through $K$.

### Lemma 1.2 (FUNCTORIALITY)

Suppose $\phi:G_r\to G_s$ satisfies

$$
\phi(H_r)\le H_s,
\qquad
\phi(K_r)\le K_s.
\tag{1.3}
$$

Then it induces a linear map

$$
\phi_V:H_r/K_r\longrightarrow H_s/K_s
\tag{1.4}
$$

which is equivariant for the induced coarse quotient map.  This includes
all insertion, deletion, duplication, and A.18 maps for which (1.3) holds.

#### Proof

For $g\in G_r$ and $v\in H_r$,

$$
\phi(gvg^{-1})=\phi(g)\phi(v)\phi(g)^{-1}.
$$

Passing to the displayed quotients proves the claim. $\square$

The two lemmas solve the earlier ``only lifting elements act'' problem for
**inner prefix transports on an abelian chief layer**.  They do not invent an
action of an unrelated label-permutation group.  A roof-coset group $X$ acts
only if its coarse action is already represented by elements of $Q$, or by
automorphisms of (1.1) preserving $V$.

## 2. Chief refinement of the entire coface diagram

Fix a finite diagram $\mathcal G$ of finite groups containing the required
arity-$3/4/5$ groups and all structural maps used by the truncated PaB
relations.  Include among its operators the relevant conjugations, cofaces,
deletions, and marking maps.  A normal subdiagram $\mathcal N$ means a choice
of normal subgroup $N_r\triangleleft G_r$ at every vertex, preserved by every
structural map and operator.

### Theorem 2.1 (DIAGRAM-CHIEF-TYPING)

For normal subdiagrams $\mathcal K<\mathcal H$ there is a finite maximal
chain

$$
\mathcal K=\mathcal H_t<\mathcal H_{t-1}<\cdots
<\mathcal H_1<\mathcal H_0=\mathcal H
\tag{2.1}
$$

of intermediate normal subdiagrams.  Every structural map descends on every
factor $\mathcal H_i/\mathcal H_{i+1}$.  If such a factor is abelian, each
of its nonzero connected supports is a diagram of elementary abelian
$p$-groups for one prime $p$; hence it is a diagram of finite-dimensional
$\mathbf F_p$-spaces and linear maps.

#### Proof

There are only finitely many componentwise subgroup choices, hence only
finitely many normal subdiagrams.  A maximal chain exists and has the first
asserted property by the definition of a subdiagram.

Let $\mathcal V$ be an abelian factor with no proper nonzero normal
subdiagram.  For each prime $p$, its componentwise $p$-primary part is
preserved by every homomorphism and every operator.  Thus minimality separates
different primes.  On a nonzero $p$-primary support, the componentwise image
$p\mathcal V$ is again a subdiagram.  Minimality forces
$p\mathcal V=0$; the alternative $p\mathcal V=\mathcal V$ is impossible for
a nonzero finite $p$-group.  Thus every component is elementary abelian.
Disconnected zero-map supports split as subdiagrams and are handled in
separate factors of the maximal chain. $\square$

This changes the correct order of construction.  One first freezes a matched
finite arity-$3/4/5$ quotient diagram and only then refines its kernel in the
category of normal diagrams.  Refining $PB_3$ and $PB_4$ independently and
later asking whether the five A.18 maps happen to respect the two chief
series is unnecessary and can fail.

The theorem is finite and non-algorithmic only in the harmless sense that a
maximal chain was chosen.  After finite tables and an ordering of subgroups
are fixed, ``take the lexicographically first maximal chain'' is a literal
deterministic selector.

## 3. Exact affine Fox formula at an abelian layer

Let a coarse GT pair already satisfy A.13--A.15 in the quotient by
$\mathcal H$.  Choose arbitrary set-theoretic lifts through
$\mathcal H/\mathcal K$; they are not assumed to satisfy the fine relations.
Every relation word then evaluates in the appropriate component of the
abelian diagram $\mathcal V=\mathcal H/\mathcal K$.

For a word $w$ in lifted generators, replacing the $j$-th lifted generator
by $c_j\widetilde g_j$ changes the residual by

$$
\sum_j\left(\frac{\partial w}{\partial g_j}\right)_{\!Q}c_j,
\tag{3.1}
$$

where every group-ring coefficient acts through Lemma 1.1.  Formula (3.1)
is exact, not a first-order approximation: while collecting the correction
terms, all products inside $\mathcal V$ commute, and every transport depends
only on the coarse prefix.

Consequently the fine relation residual has the affine form

$$
\omega(c)=\omega(0)+d_1c.
\tag{3.2}
$$

No successful fine lift occurs in the definition of $d_1$.

### 3.1 The literal five-coface pentagon derivative

Put, in the order used by (2.20)/(A.18),

$$
\begin{aligned}
b_1&=\phi_{234}(f_0),&
b_2&=\phi_{1,23,4}(f_0),&
b_3&=\phi_{123}(f_0),\\
b_4&=\phi_{1,2,34}(f_0),&
b_5&=\phi_{12,3,4}(f_0).
\end{aligned}
\tag{3.3}
$$

The coarse equation is $b_1b_2b_3=b_4b_5$.  Thus use the relator

$$
W=b_1b_2b_3b_5^{-1}b_4^{-1}.
\tag{3.4}
$$

Let $q_i$ be the image of $b_i$ in the coarse $PB_4$ quotient and let
$\lambda_i:V_3\to V_4$ be the linear map induced by the corresponding
A.18 coface.  Under the left-correction convention
$f_0\mapsto vf_0$, direct collection in the abelian kernel gives

$$
\boxed{
\begin{aligned}
D_{A.18}(v)={}&\lambda_1(v)
+q_1\lambda_2(v)
+q_1q_2\lambda_3(v)\\
&-q_1q_2q_3q_5^{-1}\lambda_5(v)
-\lambda_4(v).
\end{aligned}}
\tag{3.5}
$$

Indeed the last prefix is
$q_1q_2q_3q_5^{-1}q_4^{-1}=1$.  If
$\beta_{13}=W(b_1,\ldots,b_5)\in V_4$, then

$$
W\bigl(\phi_i(vf_0)\bigr)=\beta_{13}+D_{A.18}(v).
\tag{3.6}
$$

This is the actual A.18 Jacobian.  It is not replaced by a cyclic
$N_5$ unless a separate identity proves that reduction.

Together with the two hexagons, the one-correction version is therefore

$$
d_1(v)=
\bigl(N_2\lambda_{14}(v),\,
      N_3\lambda_{15}(v),\,
      D_{A.18}(v)\bigr),
\tag{3.7}
$$

with the same conventions as the prior joint-cocycle audit.  More generator
slots give the corresponding full Fox matrix.  The exact correction equation
is

$$
d_1(v)=-\omega(0),
\qquad v\in C_{\rm adm}.
\tag{3.8}
$$

## 4. Syzygies without a fine lift

An identity among relation words has the form

$$
\prod_j u_jr_j^{\varepsilon_j}u_j^{-1}=1
\tag{4.1}
$$

in the free PaB presentation, with $\varepsilon_j=\pm1$.  Evaluate (4.1)
on arbitrary lifts of a coarse solution.  Since every $r_j$ evaluates in
the abelian chief diagram, collecting terms gives a linear map $d_2$ from
relation residuals to the relevant syzygy fiber and gives

$$
d_2\omega(0)=0.
\tag{4.2}
$$

Apply the same identity after an arbitrary correction $c$ and subtract
(4.2).  Using (3.2) yields

$$
d_2d_1=0.
\tag{4.3}
$$

Thus both closure statements follow from literal identities of words and
the canonical coarse action.  They do not assume that the fine lift exists.

At arity five, the already reconstructed associahedral roster has six
pentagonal faces and three bifunctoriality-square faces.  Their oriented
sum is the boundary of the associahedral three-cell.  Thus the nine faces
together supply the corresponding $K_5$ identity among relators (and its
typed object/transport variants); they are **not nine independent syzygy
rows**.  Once the matched $PB_5$ level is included in the normal diagram of
Theorem 2.1, that literal boundary identity becomes a typed row of $d_2$.
A complete $H^2$ interpretation still requires a complete syzygy roster;
the direct solvability criterion (3.8) does not.

Changing the arbitrary set-theoretic lifts changes $\omega(0)$ by $d_1c$.
Hence, for any authenticated syzygy module, its class in

$$
\ker d_2/\operatorname{im}d_1
\tag{4.4}
$$

is independent of the section.  This is the honest low-degree PaB class.

## 5. The coface complex is not the presentation Fox complex

The arity coface complex

$$
L^1\xrightarrow{\mathbf D_3}L^2
\xrightarrow{\mathbf D_4}L^3,
\qquad
(\operatorname{rank}L^1,\operatorname{rank}L^2,
\operatorname{rank}L^3)=(3,6,10),
\tag{5.1}
$$

and the generator/relation/syzygy complex

$$
C^1_{\rm gen}\xrightarrow{d_1}C^2_{\rm rel}
\xrightarrow{d_2}C^3_{\rm syz}
\tag{5.2}
$$

are different objects.  In particular, the ten coordinates in (5.1) are
the ten arity-five edges, whereas the reconstructed $K_5$ boundary has nine
facets.  Their middle ranks happen to be six for different reasons.  No
argument may identify (5.1) and (5.2) from those numbers.

What is sufficient is much weaker: the actual residual may lie in a split
exact coface subcomplex of (5.2).

### Proposition 5.1 (BRUNNIAN-LINKING-ZERO)

Let

$$
\operatorname{Brun}_4=
\bigcap_{k=1}^4\ker(d_k:PB_4\to PB_3).
$$

Then

$$
\operatorname{Brun}_4\le[PB_4,PB_4].
\tag{5.3}
$$

In particular, a pentagon residual localized by BRUN-DEF has zero image in
the ordinary linking-number module $H_1(PB_4,\mathbf Z)\cong\mathbf Z^6$.

#### Proof

Write the abelianization in the edge basis $e_{ij}$.  For any pair
$\{i,j\}$ choose a strand $k\notin\{i,j\}$.  Deleting strand $k$ preserves
the $e_{ij}$ coordinate.  Therefore a vector killed by all four deletions
has zero $e_{ij}$ coefficient for every pair. $\square$

Consequently the untwisted complex (5.1), when interpreted only as the
ordinary linking-number complex, sees the BRUN-DEF residual as zero and its
splitter returns no higher correction.  Theorem 5.2 below is useful only
with a proved map into the **actual higher chief block**; a naive
$H_1(PB_r)$ identification cannot carry a nonzero Brunnian defect.

### Theorem 5.2 (SPLIT-SUBCOMPLEX-CORRECTION)

Let $L^\bullet$ be a three-term complex with

$$
\ker\mathbf D_4=\operatorname{im}\mathbf D_3,
\qquad
\Sigma\mathbf D_3=1.
\tag{5.4}
$$

Let $C^\bullet$ be the actual complex and suppose maps $i_j$ satisfy

$$
d_1i_1=i_2\mathbf D_3,
\qquad
d_2i_2=i_3\mathbf D_4.
\tag{5.5}
$$

If an actual residual has a displayed preimage

$$
\omega(0)=i_2z,\qquad \mathbf D_4z=0,
\tag{5.6}
$$

then

$$
\boxed{c=-i_1\Sigma z}
\tag{5.7}
$$

kills it.  If this $c$ belongs to $C_{\rm adm}$, it is an admissible literal
word correction.

#### Proof

By (5.4), $z=\mathbf D_3\Sigma z$.  Hence

$$
\omega(0)+d_1c
=i_2z-i_2\mathbf D_3\Sigma z=0.
\qquad\square
$$

Neither $i_2$ nor the whole actual complex needs to be an isomorphism.  If
$i_3$ is injective, (5.6)'s closure condition follows already from
$d_2\omega(0)=0$.  This replaces the earlier overly strong demand that the
entire A.13--A.18 complex be an induced or universal coface complex.

## 6. Unit-labelled forest blocks have an explicit selector

The untwisted edge complex has

$$
\begin{aligned}
D_3(e_{12})&=e_{12},&
D_3(e_{13})&=-e_{14},&
D_3(e_{23})&=e_{34},\\
D_4(e_{12})&=D_4(e_{14})=D_4(e_{34})=0,&&&\\
D_4(e_{13})&=-(e_{13}+e_{14}),&
D_4(e_{23})&=e_{34}-e_{23},&
D_4(e_{24})&=e_{25}+e_{35}.
\end{aligned}
\tag{6.1}
$$

Its nonzero incidence graph is a forest.  More importantly, the three
degree-four coordinates hit by $D_3$ are disjoint from the three coordinates
on which $D_4$ is nonzero.

### Theorem 6.1 (UNIT-FOREST-EXACTNESS)

Let $R$ be any ring.  Suppose a twisted version of (6.1) has the same zero
support, every displayed $D_3$ coefficient is a unit of $R$, and for each of
$e_{13},e_{23},e_{24}$ at least one of its two displayed $D_4$ coefficients
is a unit in a target coordinate unused by the other two columns.  Then

$$
\ker\mathbf D_4=\operatorname{im}\mathbf D_3.
\tag{6.2}
$$

Moreover the preimage selector is obtained by applying the inverses of the
three $\mathbf D_3$ pivot units coordinate by coordinate.

#### Proof

Split the middle module as

$$
L^2=P\oplus U,
\quad
P=\langle e_{12},e_{14},e_{34}\rangle,
\quad
U=\langle e_{13},e_{23},e_{24}\rangle.
$$

The three unit pivots make $\mathbf D_3:L^1\to P$ an isomorphism.
The map $\mathbf D_4$ is zero on $P$.  Projecting the images of the three
basis vectors of $U$ to their three private unit-pivot target coordinates
gives a left inverse to $\mathbf D_4|_U$.  Hence this restriction is split
injective.  Therefore $\ker\mathbf D_4=P=\operatorname{im}\mathbf D_3$,
and inversion of the first three pivots is the promised selector. $\square$

Group elements and signed group elements are units in every group ring.
Thus, on an actual block with this support, arbitrary prefix transports do
not threaten exactness and no Jacobson-radical perturbation is needed.  The
only substantive comparison gate is the support/decomposition assertion.
Equivalently, a unit-labelled incidence forest has no holonomy condition;
all labels can be gauged away along a spanning forest.

## 7. Consequence for the R07 all-stage programme

The preceding results change the remaining task as follows.

1. **Typedness is constructible.**  Use a matched finite arity-$3/4/5$
   quotient and take a diagram-chief chain.  The five A.18 maps and the six
   arity-five cofaces then descend at every stage.
2. **The actual abelian Jacobian is explicit and non-circular.**  Formula
   (3.5), the two norm rows, and the word identities define $d_1$, the
   authenticated part of $d_2$, and the closed residual before a fine lift
   is known.
3. **A full-complex comparison is unnecessary.**  It suffices to exhibit the
   residual-bearing image (5.6).  On a unit-forest block, Theorem 6.1 gives
   the correction by three pivot inversions.
4. **What remains open is sharply localized.**  One must prove, for every
   actual diagram-chief factor, that the residual lies in the forest/split
   image, or treat its normalized complement.  Fixed characteristic-three
   $J_7/J_8$ blocks from v70 are precisely possible normalized survivors.
   Finally one must replay marking, reduction, charming/heart, onto, and
   future-stage preservation for the selected word.

Hence this note does not yet prove totality of the all-stage selector or an
Ihara counterexample.  It does prove that the obstacle is **not** the
definition of the abelian A.18 action, not the descent of cofaces along a
properly chosen diagram-chief chain, and not unit twists on a forest block.
The remaining mathematical assertion is the residual-support/normalized-part
theorem plus the side-gate preservation theorem.

## 8. Provenance boundary

The exact five A.18 maps and typed residual separation are recorded in
`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md`.  The universal edge
complex and the six-pentagon/three-square arity-five skeleton are recorded
in `sol/luna_reply_157cz_b345_power_syzygy.md`.  The corrected universal
split-exactness statement and its actual-typing boundary are recorded in
`docs/notes/uniform_universal_screening_v2.md`.  The relative induced-block
and fixed $C_9/C_3$ calculations are in
`sol/proof_r07_induced_block_dovetail_selector_v70.md`.

No new GAP run, GHA run, Lean claim, external source, or numerical census is
used here.
