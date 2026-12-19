# R07 normalized Brunnian obstruction and induced detection v72

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

V71 constructs the actual abelian A.13--A.15/A.18 Jacobian before a fine
lift exists.  It also shows that the ordinary linking-number coface complex
cannot see a nonzero BRUN-DEF residual.  The correct replacement is the
normalized Brunnian part of the **actual diagram-chief factor**.

This note constructs that part canonically and proves a two-stage obstruction
theorem.  It then weakens the induced-block requirement of v70: one does not
need the whole deformation complex to be induced.  It is enough that the
resulting Brunnian obstruction quotient has identity-coset detection.  An
induced obstruction quotient has this property in every characteristic,
including characteristic three.

The conclusion is a correction-only theorem under a finite, strictly weaker
predicate on one cokernel.  The note does not prove that every actual R07
factor satisfies that predicate.

## 1. Normalization in an actual deletion diagram

Let $k$ be a finite field.  Let $A_\bullet$ be an abelian simplicial
$k$-module obtained from one abelian factor of a diagram-chief chain as in
v71.  Thus all strand deletions and duplications have descended and satisfy
the inherited simplicial identities.  Write

$$
d_i:A_n\longrightarrow A_{n-1},\qquad
s_i:A_n\longrightarrow A_{n+1}.
\tag{1.1}
$$

For $1\le i\le n$, put

$$
p_i=1-s_{i-1}d_i
\quad\text{and}\quad
P_n=p_1p_2\cdots p_n,
\tag{1.2}
$$

where the rightmost factor is applied first.  Define

$$
N_n(A)=\bigcap_{i=1}^n\ker d_i,
\qquad
Z_n(A)=N_n(A)\cap\ker d_0.
\tag{1.3}
$$

For $A_3$, which is the factor at $PB_4$, $Z_3(A)$ is exactly the
linear Brunnian part killed by all four strand deletions.

### Lemma 1.1 (EXPLICIT-NORMALIZATION)

The map $P_n$ is an idempotent with

$$
\boxed{\operatorname{im}P_n=N_n(A).}
\tag{1.4}
$$

Consequently $N_n(A)$ and $Z_n(A)=\ker(d_0|_{N_n(A)})$ are canonical
finite-dimensional subspaces.  If a group $X$ acts on the whole simplicial
factor and commutes with every $d_i,s_i$, then $P_n$, $N_n(A)$, and
$Z_n(A)$ are $X$-equivariant.

#### Proof

The simplicial identities give

$$
d_i s_{i-1}=1,
\tag{1.5}
$$

so $p_i$ kills the $d_i$-face.  Suppose $y$ is already killed by every
$d_j$ with $j>i$.  For such $j$,

$$
\begin{aligned}
d_jp_i(y)
&=d_jy-d_js_{i-1}d_i y\\
&=d_jy-s_{i-1}d_{j-1}d_i y\\
&=d_jy-s_{i-1}d_i d_jy=0.
\end{aligned}
\tag{1.6}
$$

Thus applying $p_n,p_{n-1},\ldots,p_1$ in that order puts every element
in all kernels in (1.3).  Hence $\operatorname{im}P_n\le N_n(A)$.
Every $x\in N_n(A)$ is fixed by every $p_i$, so $P_nx=x$.  This proves
(1.4), and also $P_n^2=P_n$.  Equivariance follows because (1.2) is a
polynomial in the equivariant face and degeneracy maps. $\square$

This is an actual higher-chief normalization.  It is not the projection of
$PB_4$ to its ordinary abelianization.  In particular it is compatible with
v71's fact that a literal Brunnian braid has zero ordinary linking vector.

## 2. The exact Brunnian target of one abelian chief step

Fix one row-9-preserving relative chief step whose coarse relation values
are already trivial.  Let $C$ be the
finite-dimensional $k$-space of common-word correction values which preserve
the previous marked level and lie in the relative-formation correction
domain.  The commutator part of charmingness does not shrink $C$ by v38.
Side gates which are not linear are replayed after the relation solve.

Let

$$
E:C\longrightarrow Y
\tag{2.1}
$$

be the two-hexagon block, and let

$$
\mathscr P=D_{A.18}:C\longrightarrow A_3
\tag{2.2}
$$

be the literal five-coface derivative from v71 (3.5).  For an arbitrary
commutator-word lift $f_0$, write the residual as

$$
h\in Y,\qquad \beta=D(f_0)\in A_3.
\tag{2.3}
$$

Let $R_3\le A_3$ denote the image, at this factor, of the
$PSL(2,8)$-formation residual.  Put

$$
Z_3^{\rm rel}=Z_3(A)\cap R_3.
\tag{2.4}
$$

### Proposition 2.1 (ACTUAL-BRUNNIAN-RANGE)

On the relative commutator correction domain,

$$
\boxed{
\beta\in Z_3^{\rm rel},
\qquad
\mathscr P(C)\subseteq Z_3^{\rm rel}.}
\tag{2.5}
$$

#### Proof

BRUN-DEF puts the literal pentagon defect of every commutator word in
$\operatorname{Brun}_4$.  Therefore all four deletion maps kill
$D(f_0)$, giving $\beta\in Z_3(A)$.  V33 puts the same defect in the
formation residual, so $\beta\in R_3$.

For $c\in C$, both $f_0$ and $cf_0$ are commutator words and are relative
to the same pro-$\mathcal C_S$ arithmetic base.  Their two literal defects
are Brunnian and formation-residual supported.  At the abelian chief factor
their difference is exactly $\mathscr P(c)$ by the affine Fox formula.
The intersection in (2.4) is a subspace, proving the second assertion.
$\square$

Thus the actual higher Brunnian target is obtained without identifying it
with $H_1(PB_4)$ and without a complete relation-syzygy resolution.

## 3. Two-stage normalized obstruction

The affine hexagon solution set is

$$
\mathcal A(h)=\{c\in C:E(c)=-h\}.
\tag{3.1}
$$

Assume first that it is nonempty, and choose $c_0\in\mathcal A(h)$.  Put

$$
H=\ker(E:C\to Y),
\qquad
\eta(c_0)=\beta+\mathscr P(c_0)\in Z_3^{\rm rel},
\tag{3.2}
$$

and define the normalized obstruction space

$$
\boxed{
\mathcal O_{\rm Br}
=Z_3^{\rm rel}/\mathscr P(H).}
\tag{3.3}
$$

### Theorem 3.1 (NORMALIZED-BRUN-REC)

There is a common-word correction satisfying both hexagons and the ordered
pentagon if and only if

$$
\boxed{
\mathcal A(h)\ne\varnothing
\quad\text{and}\quad
[\eta(c_0)]=0\text{ in }\mathcal O_{\rm Br}.}
\tag{3.4}
$$

The class is independent of $c_0$.  If a based linear section

$$
S:\mathscr P(H)\longrightarrow H,
\qquad \mathscr P S=1,
\tag{3.5}
$$

is fixed, then a literal relation correction is

$$
\boxed{c=c_0-S(\eta(c_0)).}
\tag{3.6}
$$

#### Proof

Every hexagon solution is uniquely of the form $c_0+z$ with $z\in H$.
Its pentagon residual is

$$
\eta(c_0)+\mathscr P(z).
\tag{3.7}
$$

It can vanish exactly when the class in (3.4) is zero.  Replacing $c_0$
by $c_0+z_0$ changes $\eta$ by $\mathscr P(z_0)$, so the class is
intrinsic.  Formula (3.6) follows from (3.5). $\square$

With fixed bases, Gaussian elimination gives the first $c_0$, a basis of
$H$, the image $\mathscr P(H)$, and the section $S$.  If either condition
in (3.4) fails, a left-nullspace row is a complete linear obstruction for
this typed abelian factor.  No forest, linking-number, or ordinary finite
group cohomology identification is used.

Theorem 3.1 is the arbitrary-finite-chief analogue of the lower-central
recursion in v31.  The difference is that $Z_3^{\rm rel}$ is formed inside
the actual finite diagram-chief factor rather than an integral free-Lie
graded layer.

## 4. Identity-coset detection needs only the obstruction quotient

Let a finite group $X$ act on $C,Y,Z_3^{\rm rel}$, assume $E$ and
$\mathscr P$ are $X$-equivariant, and encode the complete roof orbit so that

$$
h\in Y^X,
\qquad
\beta\in (Z_3^{\rm rel})^X.
\tag{4.1}
$$

The individual affine solution $c_0$ need not be $X$-fixed.

### Lemma 4.1 (INVARIANT-OBSTRUCTION)

The class

$$
o=[\eta(c_0)]\in\mathcal O_{\rm Br}
\tag{4.2}
$$

is $X$-fixed.

#### Proof

For $x\in X$, equivariance and (4.1) show that $xc_0$ is another point of
$\mathcal A(h)$.  Hence $xc_0-c_0\in H$, and

$$
x\eta(c_0)-\eta(c_0)
=\mathscr P(xc_0-c_0)\in\mathscr P(H).
\tag{4.3}
$$

Thus the quotient class is fixed. $\square$

Now let $A\le X$ be the arithmetic stabilizer.  For a $kA$-module $W$,
write

$$
M=\operatorname{Ind}_A^XW=kX\otimes_{kA}W.
\tag{4.4}
$$

Choose the identity coset first and let $\pi_e:M\to W$ be its coefficient
projection.

### Lemma 4.2 (INDUCED-INVARIANT-DETECTION)

Restriction of $\pi_e$ gives an isomorphism

$$
\boxed{M^X\xrightarrow{\ \sim\ }W^A.}
\tag{4.5}
$$

This holds over every field, even when $\operatorname{char}k$ divides
$[X:A]$.

#### Proof

Write an element using left-coset representatives as
$m=\sum_{t\in T}t\otimes w_t$.  If $m$ is $X$-fixed, transitivity on
$X/A$ determines every $w_t$ from $w_e$, and invariance under $A$ forces
$w_e\in W^A$.  Hence $\pi_e$ is injective on $M^X$.

Conversely, for $w\in W^A$ the element

$$
m_w=\sum_{t\in T}t\otimes w
\tag{4.6}
$$

is independent of the chosen coset representatives and is $X$-fixed:
if $xt=t'a$ with $a\in A$, then
$x(t\otimes w)=t'\otimes aw=t'\otimes w$.  Its identity component is
$w$. $\square$

### Theorem 4.3 (OBSTRUCTION-INDUCED-SELECTOR)

Keep (4.1), and assume that the normalized obstruction quotient has a
displayed $X$-isomorphism

$$
\mathcal O_{\rm Br}\cong\operatorname{Ind}_A^XW.
\tag{4.7}
$$

If the known arithmetic lift kills the identity-coset obstruction,

$$
\pi_e(o)=0,
\tag{4.8}
$$

then $o=0$.  Hence (3.6) supplies a deterministic relation correction.

#### Proof

Lemma 4.1 gives $o\in\mathcal O_{\rm Br}^X$.  Under (4.7), Lemma 4.2 says
that identity-coset projection is injective on this invariant subspace.
Equation (4.8) therefore gives $o=0$.  Apply Theorem 3.1. $\square$

The real minimal hypothesis is only

$$
\ker\bigl(
\mathcal O_{\rm Br}^X\xrightarrow{\pi_e}W^A
\bigr)=0.
\tag{4.9}
$$

Induction is a finite, easily serialized sufficient certificate for
(4.9).  This is strictly weaker than v70's demand that the entire
generator/relation/syzygy complex be induced.

## 5. What must now be compared in the actual R07 diagram

At one abelian diagram-chief factor, the smallest finite receipt is now:

1. the descended deletion and duplication matrices and the normalization
   projector $P_3$ of (1.2);
2. the exact common-word relative domain $C$, two-hexagon matrix $E$, and
   literal A.18 matrix $\mathscr P$;
3. bases of $Z_3^{\rm rel}$, $H$, and the cokernel
   $\mathcal O_{\rm Br}$;
4. the actual roof-orbit action on these spaces and equivariance of
   $E,\mathscr P$;
5. either the identity-detection kernel (4.9), or an induced decomposition
   (4.7), together with the arithmetic identity component;
6. replay of marking, reduction, charming/heart, onto, and future-stage
   admissibility for the selected literal word.

The moving three-coset part is harmless once it occurs in
$\mathcal O_{\rm Br}$ as an induced block: characteristic three introduces
no averaging denominator.  Possible fixed $J_7/J_8$ phenomena from v70
can survive only in the fixed part of this **obstruction quotient**, not
merely because such Jordan blocks occur somewhere in the much larger
coefficient complex.

This is the main reduction of the note:

$$
\boxed{
\text{compare the normalized Brunnian cokernel, not the whole A.18
deformation complex}.}
\tag{5.1}
$$

## 6. Boundary

Proposition 2.1 closes the canonical support question at every abelian
diagram-chief step: the relative pentagon residual and all permitted
pentagon variations lie in $Z_3^{\rm rel}$.  Theorem 3.1 gives the exact
finite obstruction and a closed selector whenever it vanishes.  Theorem
4.3 proves its vanishing on every induced moving obstruction block whose
arithmetic component is zero.

What is not proved is that every actual R07 obstruction quotient has only
such moving blocks, that its fixed part has zero obstruction, or that the
selected relation correction preserves every side gate and every future
safe predicate.  Therefore no all-stage correction-only theorem, 972
witness, or Ihara counterexample is declared here.

No GAP, GHA, Lean, external-source, or numerical-census input is used.
